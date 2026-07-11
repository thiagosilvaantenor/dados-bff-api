import json
from src.process_csv import lambda_handler
from src.utils.logger import Logger

logger = Logger().get_logger()


def run_real_test():
    s3_event = {
        "Records": [
            {
                "s3": {
                    "bucket": {"name": "data-project-upload-thiago-2026"},
                    "object": {"key": "exemplo_csv.csv"},
                }
            }
        ]
    }

    logger.info("Iniciando execução local sem mocks, batendo na AWS\n")

    response = lambda_handler(s3_event, context=None)

    logger.info("\n Execução finalizada")
    logger.info(f"Retorno da Lambda: {json.dumps(response, indent=2)}")


if __name__ == "__main__":
    run_real_test()
