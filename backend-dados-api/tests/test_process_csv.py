import pytest
import boto3
import os
from moto import mock_aws

from src.process_csv import lambda_handler


@pytest.fixture
def mock_aws_env(monkeypatch):
    """Cria um s3 falso e a tabela falsa do DynamoDB"""

    # ---- MOCK VAR ENV ----
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "testing")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "testing")
    monkeypatch.setenv("AWS_SECURITY_TOKEN", "testing")
    monkeypatch.setenv("AWS_SESSION_TOKEN", "testing")
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")

    with mock_aws():
        # Configurando o S3
        s3 = boto3.client("s3", region_name="us-east-1")
        nome_do_bucket = "bucket-dados-processamento"

        # Cria s3 falso
        s3.create_bucket(Bucket=nome_do_bucket)

        # Faz upload
        s3.put_object(
            Bucket=nome_do_bucket,
            Key="relatorio_teste.csv",
            Body="id,nome\n1,John\n2,Mary",
        )

        # Configurando o dynamodb
        dynamodb = boto3.client("dynamodb", region_name="us-east-1")
        table_name = "tabela-resultados"

        # Cria a tabela definindo que a chave primaria (Partition Key) será o nome do arquivo
        dynamodb.create_table(
            TableName=table_name,
            KeySchema=[{"AttributeName": "filename", "KeyType": "HASH"}],
            AttributeDefinitions=[{"AttributeName": "filename", "AttributeType": "S"}],
            BillingMode="PAY_PER_REQUEST",
        )

        # Avisa a lambda o nome da tabela via variavel de ambiente
        monkeypatch.setenv("DYNAMODB_TABLE", table_name)

        yield


CENARIOS_PROCESSAMENTO = [
    (
        "Caminho feliz - CSV perfeito",
        "id,nome\n1,John\n2,Mary",
        2
    ),
    (
        "Ignorar linhas em brnaco no final",
        "id,nome\n1,Leon\n2,Mary\n\n\n",
        2
    ),
    (
        "Ficheiro apenas com cabeçalho (sem dados)",
        "id,nome\n",
        0
    )
]

# Teste Parametrizado
@pytest.mark.parametrize("descricao, conteudo_csv, linhas_esperadas", CENARIOS_PROCESSAMENTO)
def test_deve_processar_csv_corretamente_segundo_o_cenario(mock_aws_env, descricao,conteudo_csv, linhas_esperadas):
    """
    Testa múltiplos cenários de formatação de CSV para garantir que a Lambda 
    conta apenas as linhas de dados válidas e regista no DynamoDB.
    """
    # ARRANGE
    nome_cenario = f"relatorio_{descricao.replace(" ", "_")}.csv"

    s3 = boto3.client("s3",region_name="us-east-1")

    s3.put_object(
        Bucket="bucket-dados-processamento",
        Key=nome_cenario,
        Body=conteudo_csv
    )

    evento_s3 = {
        "Records": [
            {
                "s3": {
                    "bucket": {"name": "bucket-dados-processamento"},
                    "object": {"key" : nome_cenario},
                }
            }
        ]
    }

    response = lambda_handler(evento_s3, None)

    # Assert
    # Verifica resposta da lambda
    assert response['statusCode'] == 200
    assert response['linhas_processadas'] == linhas_esperadas

    # Verifica o estado no DynamoDb
    dynamodb = boto3.resource("dynamodb", region_name="us-east-1")
    tabela = dynamodb.Table("tabela-resultados")

    item_guardado = tabela.get_item(Key={"filename": nome_cenario})

    assert "Item" in item_guardado
    assert item_guardado['Item']['linhas'] == linhas_esperadas
    assert item_guardado['Item']['status'] == "PROCESSADO"




# def test_deve_ler_e_contar_linhas_csv(mock_aws_env):
#     # Arrange: Simula a estrutura exata do evento que o S3 envia para a lambda

#     event_s3 = {
#         "Records": [
#             {
#                 "s3": {
#                     "bucket": {"name": "bucket-dados-processamento"},
#                     "object": {"key": "relatorio_teste.csv"},
#                 }
#             }
#         ]
#     }

#     # Act: Executamos a nossa lambda passando o evento do S3
#     response = lambda_handler(event_s3, None)

#     # Assert: Nossa regra de negócio (por enquanto) é contar quantas linhas o csv tem
#     assert response["statusCode"] == 200
#     # Tem 2 linhas de dados (ignorando cabeçalho)
#     assert response["linhas_processadas"] == 2

#     # Assert Banco de dados: checa se salvou no DynamoDB
#     dynamodb = boto3.resource("dynamodb", region_name="us-east-1")
#     table = dynamodb.Table("tabela-resultados")

#     # Busca o item pela chave primaria (filename)
#     saved_item = table.get_item(Key={"filename": "relatorio_teste.csv"})

#     # Verificamos se o item existe e se as linhas batem
#     assert "Item" in saved_item
#     assert saved_item["Item"]["linhas"] == 2
#     assert saved_item["Item"]["status"] == "PROCESSADO"


# def test_deve_ignorar_linhas_em_branco_no_final(mock_aws_env):
#     # Arrange Sobe arquivo sujo (\n no final) no s3
#     s3 = boto3.client("s3", region_name="us-east-1")
#     dirty_file = "id,nome\n1,Leon,\n2,Mary\n"
#     s3.put_object(
#         Bucket="bucket-dados-processamento", Key="relatorio_sujo.csv", Body=dirty_file
#     )

#     # Cria evento
#     s3_event = {
#         "Records": [
#             {
#                 "s3": {
#                     "bucket": {"name": "bucket-dados-processamento"},
#                     "object": {"key": "relatorio_sujo.csv"},
#                 }
#             }
#         ]
#     }

#     # Act
#     response = lambda_handler(s3_event, None)

#     # Assert: Precisa ignorar espaços vazios
#     # Resultado precisa ser 2 linhas uteis
#     assert response["linhas_processadas"] == 2

#     # Assert Banco de dados: checa se salvou no DynamoDB
#     dynamodb = boto3.resource("dynamodb", region_name="us-east-1")
#     table = dynamodb.Table("tabela-resultados")

#     # Busca o item pela chave primaria (filename)
#     saved_item = table.get_item(Key={"filename": "relatorio_sujo.csv"})

#     # Verificamos se o item existe e se as linhas batem
#     assert "Item" in saved_item
#     assert saved_item["Item"]["linhas"] == 2
#     assert saved_item["Item"]["status"] == "PROCESSADO"
