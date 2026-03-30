import boto3
import json
import os


def lambda_handler(event, context):
    # Pegar o nome do bucket das variaveis de ambiente
    bucket_name = os.environ.get("BUCKET_NAME")

    # Extrair o nome do arquivo que veio na requisição HTTP
    query_params = event.get("queryStringParameters") or {}
    file_name = query_params.get("filename")

    if file_name == None:
        return {
            "statusCode": 400,
            "headers": {
                # TODO: Verificar se tem maneira de fazer mais bonito e especificar as origens permitidas
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({"error": "Campo 'filename é obrigatório"}),
        }
    # Inicialisar cliente do s3 do boto3
    s3_client = boto3.client("s3")

    # Gerar a URL pré-assinada (Pressigned URL)
    response = s3_client.generate_presigned_url(
        ClientMethod="put_object", Params={"Bucket": bucket_name, "Key": file_name}
    )

    return {
        "statusCode": 200,
        "headers": {
            # TODO: Verificar se tem maneira de fazer mais bonito e especificar as origens permitidas
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps({"upload_url": response}),
    }
