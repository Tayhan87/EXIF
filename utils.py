import os

for root,dirs,files in os.walk("/usr/share/fonts"):  #finding available fonts on kaggle
    for file in files:
        if file.endswith(".ttf"):
            print(os.path.join(root,file))
