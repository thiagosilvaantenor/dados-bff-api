import pytest
import boto3
import json
from moto import mock_aws

from src.generate_upload_url import lambda_handler


@pytest.fixture
def mock_s3(monkeypatch):
    """Fixture do pytest: Prepara o terreno antes do teste rodar"""
    with mock_aws():
        bucket_name = "meu-bucket-local"
        # variavel de ambiente que a lambda vai ler
        monkeypatch.setenv("BUCKET_NAME", bucket_name)
        # Cria bucket no s3 mockado
        s3_client = boto3.client("s3", region_name="us-east-1")
        s3_client.create_bucket(Bucket=bucket_name)

        # Entrega esse ambiente para o teste
        yield s3_client


def test_deve_gerar_url_pre_assinada(mock_s3):
    """
    Testa se vai ser gerado url pre assinada:
      com codigo 200, campo upload_url e o nome do arquivo como valor no body
    """
    # Arrange (Preparação): Simula o request HTTP que o angular fará
    mock_event = {"queryStringParameters": {"filename": "dados.csv"}}

    # Act (Ação): Executa a funçao passando o evento
    response = lambda_handler(mock_event, None)

    # Assert (Verificação): Validamos se a resposta faz sentido
    assert response["statusCode"] == 200

    # Verifica header do cors
    headers_response = response.get("headers", {})
    # Verifica se existe header do cors
    assert "Access-Control-Allow-Origin" in headers_response
    assert headers_response["Access-Control-Allow-Origin"] == "*"

    body = json.loads(response["body"])
    assert "upload_url" in body
    # A URL gerada precisa conter o nome do arquivo
    assert "dados.csv" in body["upload_url"]


def test_se_requisicao_sem_file_name_retorna_400(mock_s3):
    """Testa se caso a requisição recebida venha sem filename,
        deve retornar codigo 400 e ter campo error no body
    Args:
        mock_s3 (_type_): fixture de mock
    """
    # Arrange - Preparação request sem filename
    event_mock = {}

    # Act - ação executa a função
    response = lambda_handler(event_mock, None)

    # Assert - valida se o codigo é 400
    assert response["statusCode"] == 400

    # Verifica header do cors
    headers_response = response.get("headers", {})
    # Verifica se existe header do cors
    assert "Access-Control-Allow-Origin" in headers_response
    assert headers_response["Access-Control-Allow-Origin"] == "*"

    assert "error" in response["body"]
