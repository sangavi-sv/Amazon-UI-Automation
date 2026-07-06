import logging
from pathlib import Path


class Logger:
    """
    Simple reusable logger for the framework
    """

    _logger = None

    @staticmethod
    def get_logger():

        if Logger._logger is None:

            log_dir = Path(__file__).resolve().parents[1] / "Reports"
            log_dir.mkdir(exist_ok=True)

            log_file = log_dir / "automation.log"

            logging.basicConfig(
                level=logging.INFO,
                format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
                handlers=[
                    logging.FileHandler(log_file),
                    logging.StreamHandler()
                ]
            )

            Logger._logger = logging.getLogger("PlaywrightFramework")

        return Logger._logger