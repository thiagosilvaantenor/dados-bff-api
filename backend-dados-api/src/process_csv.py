import boto3
from src.config import settings

from src.utils.logger import Logger

logger = Logger().get_logger()


def lambda_handler(event, context):
    # iniciar cliente s3
    s3_client = boto3.client("s3")

    # Navegar no dict do evento para descobrir onde o arquivo caiu
    bucket = event["Records"][0]["s3"]["bucket"]["name"] or {}
    file_name = event["Records"][0]["s3"]["object"]["key"] or {}

    if bucket == None and file_name == None:
        # TODO: tratamento de exceção
        pass

    # Pedir o arquivo para o s3
    response = s3_client.get_object(Bucket=bucket, Key=file_name)
    csv_file = response["Body"] or {}

    logger.info(f"Objeto= {file_name} encontrado no bucket={bucket}")

    # Ler e decodificar o arquivo
    text_csv = csv_file.read().decode("utf-8")

    # Processa os dados (regra inicial) conta quantas linhas foram processadas, excluindo a do cabeçalho
    array_csv = text_csv.split("\n")
    # Garante que não terão linhas em branco
    clean_lines = [line for line in array_csv if line.strip()]

    processed_lines = len(clean_lines) - 1

    logger.info(f"Arquivo contem {processed_lines} linhas")

    logger.info(f"A iniciar processamento no ambiente: {settings.current_env}")
    # Salva resultado no dynamodb
    table_name = settings.DYNAMODB_TABLE
    logger.info(f"Tabela alvo: {table_name}")
    dynamodb = boto3.resource("dynamodb")
    table = dynamodb.Table(table_name)

    table.put_item(
        Item={"filename": file_name, "linhas": processed_lines, "status": "PROCESSADO"}
    )
    logger.info("Processameto finalizado com sucesso")
    return {"statusCode": 200, "linhas_processadas": processed_lines}
