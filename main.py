"""Ponto de entrada do Gerenciador de Tarefas.

Uso: ``python main.py`` (adicione ``--debug`` para logs de depuração).
"""

import argparse
import logging

import gui


def main():
    parser = argparse.ArgumentParser(description="Gerenciador de Tarefas")
    parser.add_argument("--debug", action="store_true",
                        help="Executar em modo de depuração")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.debug else logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )
    logging.info("Iniciando o Gerenciador de Tarefas")
    if args.debug:
        logging.debug("Modo de depuração ativado")

    gui.run()


if __name__ == "__main__":
    main()
