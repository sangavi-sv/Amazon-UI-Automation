from pathlib import Path


class Screenshot:

    @staticmethod
    def take_screenshot(page, name: str):

        screenshot_dir = Path(__file__).resolve().parents[1] / "Screenshots"
        screenshot_dir.mkdir(exist_ok=True)

        file_path = screenshot_dir / f"{name}.png"

        page.screenshot(path=str(file_path), full_page=True)

        return str(file_path)