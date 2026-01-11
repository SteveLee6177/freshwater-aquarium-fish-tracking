from roboflow import Roboflow
from dotenv import load_dotenv
import os
load_dotenv()

API_KEY = os.environ.get('ROBOFLOW_KEY')

rf = Roboflow(api_key=API_KEY)
project = rf.workspace("fishdetection-jktko").project("fish-detection-8jhpr")
version = project.version(2)
dataset = version.download("yolov8")