from instagrapi import Client
from decouple import config
import logging
import os
from pathlib import Path
import sys


logging.basicConfig(
    level=logging.INFO,
    format="[%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
for _name in ("instagrapi", "private_request", "public_request", "graphql_request"):
    logging.getLogger(_name).setLevel(logging.WARNING)

logger = logging.getLogger(__name__)


session_id = config("SESSIONID", default=None)

DOWNLOAD_PATH = config("DOWNLOAD_PATH", default="./temp") or "./temp"

DOWNLOAD_DIR = Path(DOWNLOAD_PATH).absolute()
DOWNLOAD_DIR.mkdir(exist_ok=True)

if not session_id:
    raise ValueError("SESSIONID is required")

cl = Client()

if not os.path.exists("INSTAGRAMsettings.json"):
    cl.login_by_sessionid(session_id)
    cl.dump_settings("INSTAGRAMsettings.json")
    
cl.load_settings("INSTAGRAMsettings.json")


def download_item(md_pk) -> str:
    """_summary_

    Args:
        md_pk (str): media pk

    Raises:
        ValueError: Error while downloading

    Returns:
        path (str): saved path 
    """
    
    md = cl.media_info(md_pk)
    
    path_dir = None
    
    try :
    
        match(md.media_type):
            case 1:
                logger.info("STRTING DOWNLOAD PHOTO")
                path = f"{md.user.username}/{md.pk}"
                Path(DOWNLOAD_DIR/md.user.username).mkdir( exist_ok=True)
                path_dir = Path(DOWNLOAD_DIR/path)
                path_dir.mkdir(exist_ok=True)
                
                cl.photo_download(md.pk, folder=path_dir)
                
                logger.info("DOWNLOAD ENDED")
                
                
                
            case 2:
                match(md.product_type):
                    case "feed":
                        logger.info("STRTING DOWNLOAD FEED")
                        
                        path = f"{md.user.username}/{md.pk}"
                        Path(DOWNLOAD_DIR/md.user.username).mkdir( exist_ok=True)
                        path_dir = Path(DOWNLOAD_DIR/path)
                        path_dir.mkdir(exist_ok=True)
                        
                        cl.video_download(md.pk, folder=path_dir)
                        
                        logger.info("DOWNLOAD ENDED")
                        
                        
                    case "igtv":
                        logger.info("STRTING DOWNLOAD IGTV")
                        
                        path = f"{md.user.username}/{md.pk}"
                        Path(DOWNLOAD_DIR/md.user.username).mkdir( exist_ok=True)
                        path_dir = Path(DOWNLOAD_DIR/path)
                        path_dir.mkdir(exist_ok=True)
                        
                        cl.igtv_download(md.pk, folder=path_dir)
                        
                        logger.info("DOWNLOAD ENDED")
                        
                        
                    case "clips":
                        logger.info("STRTING DOWNLOAD CLIPS")
                        
                        path = f"{md.user.username}/{md.pk}"
                        Path(DOWNLOAD_DIR/md.user.username).mkdir( exist_ok=True)
                        path_dir = Path(DOWNLOAD_DIR/path)
                        path_dir.mkdir(exist_ok=True)
                        
                        cl.clip_download(md.pk, folder=path_dir)
                        
                        logger.info("DOWNLOAD ENDED")
                        
                    
                    case _:
                        raise ValueError(f"ProductType not supported: {md.product_type}")
            case 8:
                logger.info("STRTING DOWNLOAD ALBUM")
                path = f"{md.user.username}/{md.pk}"
                Path(DOWNLOAD_DIR/md.user.username).mkdir( exist_ok=True)
                path_dir = Path(DOWNLOAD_DIR/path)
                path_dir.mkdir(exist_ok=True)
                cl.album_download(md.pk, path_dir.absolute())
                logger.info("DOWNLOAD ENDED")
                
            
            case _:
                raise ValueError(f"MediaType not supported: {md.media_type}")
    except Exception as e:
        logger.error(e)
        raise ValueError("Error in Downloading\nDownload CANCELED")
            
    return path_dir

def download_by_url(url:str)-> str:
    """_summary_

    Args:
        url (str): reels or ... link

    Returns:
        saved_path (str): saved path
    """
    try:
        md_pk = cl.media_pk_from_url(url)
    except Exception as e:
        logger.error(e)
        raise ValueError("Error while get link INFO")
    
    saved_path = download_item(md_pk)
    
    return saved_path
    
def main():
    
    file_args = sys.argv[1:]
        
    if not file_args:
    
        user_inputs = input("Enter one or more Instagram post url (seprate with ',' ): ").split(",")
    
    else:
        user_inputs = file_args
    
    user_inputs = list(filter(lambda item:item.strip(), user_inputs))
    
    if not user_inputs:
        logger.error("url is required !")
        return 
    
    for i, link in enumerate(user_inputs):
        downloaded_path = download_by_url(link)

        logger.info("%s. You can see in %s", i, downloaded_path)
    
    sys.exit()
    
if __name__ == "__main__":
    main()

