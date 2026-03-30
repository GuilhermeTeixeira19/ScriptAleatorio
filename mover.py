import os
import shutil
import random
import time

FRAMES_PATH = r'C:\wrinkle_model\images'
TRAIN_FOLDER = r'C:\wrinkle_model\datasets\train'
VAL_FOLDER = r'C:\wrinkle_model\datasets\val'

frames = os.listdir(FRAMES_PATH)
length = len(frames)

print(frames)
random.shuffle(frames)
print(frames)

# Declaro a proporcação de 100% e 1% de todas as fotos a serem usadas
proporcao = 0
porcento = length / 100;
proporcaomax = length

for f in frames:
    
    frame_num = frames
    frame = os.path.join(FRAMES_PATH, f)
    
    # Proporção - divide 7 frames aleatórios pra train e depois 3 pra val, 7/10 = 70% e 3/10 30% (isso testando com 10 fotos)
    if proporcao < porcento * 70:
        
        print(proporcao, ' - ', proporcaomax, ' - train')
        
        proporcao += 1
        copy = os.path.join(TRAIN_FOLDER, f)
        shutil.copy2(frame, copy)
        
    elif proporcao < proporcaomax:
        
        print(proporcao, ' - ', proporcaomax, ' - val')
        
        proporcao += 1
        copy = os.path.join(VAL_FOLDER, f)
        shutil.copy2(frame, copy)
        
    else:
        proporcao = 0
        
        