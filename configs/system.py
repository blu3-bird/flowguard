from pathlib import Path


class project_dir():

    ROOT_DIR = Path(__file__).parent.parent.absolute()

    DATA_DIR = ROOT_DIR/'data'

    RAW_DATA = DATA_DIR/'raw'

    CLEANED_DIR = DATA_DIR/'cleaned'

    FEATURED_DIR = DATA_DIR/'featured'