import cv2
import os

# Szét kell válogatni a képeket könyvtárakba aszerint, hogy hol van a dátum pontosan a képben!
input_folder = r"./img"
output_folder = r"./img/done"
os.makedirs(output_folder, exist_ok = True)

# Alap ablakméret
# w, h = 582, 135
w, h = 762, 129
# w, h = 583, 148

# Eltolások jobbra/balra és fel/le
# dx = 220  # beljebb a széltől (x irány)
# dy = 180  # feljebb a széltől (y irány)

dx = 140  # beljebb a széltől (x irány)
dy = 80  # feljebb a széltől (y irány)

# dx = 226  # beljebb a széltől (x irány)
# dy = 233  # feljebb a széltől (y irány)

kernel_size = (201, 201)

for filename in os.listdir(input_folder):
    if filename.lower().endswith((".jpg", ".jpeg", ".png")):
        filepath = os.path.join(input_folder, filename)
        img = cv2.imread(filepath)
        if img is None:
            continue

        height, width = img.shape[:2]

        # Jobb alsó sarok koordinátái eltolással
        x2 = width - dx
        y2 = height - dy
        x1 = x2 - w
        y1 = y2 - h

        # Kivágott terület és blur
        roi = img[y1:y2, x1:x2]
        roi_blurred = cv2.GaussianBlur(roi, kernel_size, 0)

        # Visszahelyezés az eredeti képbe
        img[y1:y2, x1:x2] = roi_blurred

        # Mentés új mappába
        cv2.imwrite(os.path.join(output_folder, filename), img)
