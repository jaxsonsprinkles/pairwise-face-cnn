from retinaface import RetinaFace
from PIL import Image
import matplotlib.pyplot as plt

path = 'data/raw/image.png'
image = Image.open(path)
# Detect faces in sample image and expand face by 30% to get hair, chin, etc
boxes = RetinaFace.detect_faces(path)
faces = RetinaFace.extract_faces(path, align=True, expand_face_area=30)

if len(boxes.keys()) == 1:
    box = boxes["face_1"]["facial_area"]

    # Is face more than 20% of image area
    if box and (box[2]-box[0])*(box[3]-box[1]) > image.size[0]*image.size[1]*0.15:
        # Resize to 224x224 and save as jpg
        Image.fromarray(faces[0]).resize((224, 224), Image.Resampling.LANCZOS).save(
            path.replace('raw', 'face_crops').replace('.png', '.jpg'))
    else:
        print(f"{path} face is too small or not detected")
else:
    print(f"{path} has {len(boxes.keys())} faces, expected 1")
