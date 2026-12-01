from instagrapi import Client
from decouple import config
import os
from pathlib import Path
import sys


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
                print("STRTING DOWNLOAD PHOTO")
                path = f"{md.user.username}/{md.pk}"
                Path(DOWNLOAD_DIR/md.user.username).mkdir( exist_ok=True)
                path_dir = Path(DOWNLOAD_DIR/path)
                path_dir.mkdir(exist_ok=True)
                
                cl.photo_download(md.pk, folder=path_dir)
                
                print("DOWNLOAD ENDED")
                
                
                
            case 2:
                match(md.product_type):
                    case "feed":
                        print("STRTING DOWNLOAD FEED")
                        
                        path = f"{md.user.username}/{md.pk}"
                        Path(DOWNLOAD_DIR/md.user.username).mkdir( exist_ok=True)
                        path_dir = Path(DOWNLOAD_DIR/path)
                        path_dir.mkdir(exist_ok=True)
                        
                        cl.video_download(md.pk, folder=path_dir)
                        
                        print("DOWNLOAD ENDED")
                        
                        
                    case "igtv":
                        print("STRTING DOWNLOAD IGTV")
                        
                        path = f"{md.user.username}/{md.pk}"
                        Path(DOWNLOAD_DIR/md.user.username).mkdir( exist_ok=True)
                        path_dir = Path(DOWNLOAD_DIR/path)
                        path_dir.mkdir(exist_ok=True)
                        
                        cl.igtv_download(md.pk, folder=path_dir)
                        
                        print("DOWNLOAD ENDED")
                        
                        
                    case "clips":
                        print("STRTING DOWNLOAD CLIPS")
                        
                        path = f"{md.user.username}/{md.pk}"
                        Path(DOWNLOAD_DIR/md.user.username).mkdir( exist_ok=True)
                        path_dir = Path(DOWNLOAD_DIR/path)
                        path_dir.mkdir(exist_ok=True)
                        
                        cl.clip_download(md.pk, folder=path_dir)
                        
                        print("DOWNLOAD ENDED")
                        
                    
                    case _:
                        raise ValueError(f"ProductType not supported: {md.product_type}")
            case 8:
                print("STRTING DOWNLOAD ALBUM")
                path = f"{md.user.username}/{md.pk}"
                Path(DOWNLOAD_DIR/md.user.username).mkdir( exist_ok=True)
                path_dir = Path(DOWNLOAD_DIR/path)
                path_dir.mkdir(exist_ok=True)
                cl.album_download(md.pk, path_dir.absolute())
                print("DOWNLOAD ENDED")
                
            
            case _:
                raise ValueError(f"MediaType not supported: {md.media_type}")
    except Exception as e:
        print(e)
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
        print(e)
        raise ValueError("Error while get link INFO")
    
    saved_path = download_item(md_pk)
    
    return saved_path
    
def main():
    
    file_args = sys.argv[1:]
    
    if not file_args:
    
        user_input = input("Enter a Instagram post url ( link ) : ").strip()
    
    else:
        user_input = file_args[0].strip()
    
    if not user_input:
        print("url is required !")
        return 
    
    downloaded_path = download_by_url(user_input)
    
    print(f"You can see in {downloaded_path}")
    
if __name__ == "__main__":
    main()

