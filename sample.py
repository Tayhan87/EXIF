import matplotlib.pyplot as plt
from PIL import Image,ImageOps,ImageDraw,ImageFont
from PIL.ExifTags import TAGS

title_height = 300

img = Image.open("/kaggle/input/datasets/nazminakter0011/randompic/pic.jpg")
print(img.size)
plt.figure(figsize=(20,10))

exif = img.getexif() # exif -> Exchangeble Image File Format
print(exif)          # printing Image metadata of that image

exif[274] = 6       
"""
Orientation(code - 274) -> 1 to 8 (
 1 = Normal 
 2 = Mirrorleft-right
 3 = Rotate 180° 
 4 = Mirror top-bottom 
 5 = Mirror left-right + rotate 270°
 6 = Rotate 90° clockwise 
 7 = Mirror left-right + rotate 90° 
 8 = Rotate 270° clockwise (or 90° counterclockwise))
"""
        
for tag_id,value in exif.items():         #in exif info metadata written in id.  so Tags[id] represents actual meaning of that id
    print(f"{TAGS[tag_id]} : {value}")

img.info["exif"]=exif.tobytes()           #overwrite the the metadata

new_exif = img.getexif()
print(new_exif)
print("\n")

plt.subplot(1,2,1)                 #subplot(1,2,1)-> row 1 & col 2 & position 1. subplot(2,2,3) -> row 2 & col 2 & position 3
plt.axis("off")                    #show no axis on sides  
plt.title("Without exif")          #show title on the above of plot.No edit on actual image
plt.imshow(img)                    # draw the image on the canvas

img2 = ImageOps.exif_transpose(img)   # if orientation is other than 1 change it to 1.means makes the image straight.

plt.subplot(1,2,2)
plt.axis("off")
plt.title("with exif")
plt.imshow(img2)
plt.show()

font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 200) #since default font is very small.

img_dir = "/kaggle/working/"
sbs=Image.new("RGB",(img.width+20+img2.width,img2.height+title_height),"gray") #creating canvas
sbs.paste(img,(0,title_height))   # paste 1st photo on the canvas 
sbs.paste(img2,(img.width+20,title_height)) #paste 2nd photo on the canvas

draw=ImageDraw.Draw(sbs) #for editting the photo

text1 = "Without EXIF(custom 274=6)"
text2 = "With EXIF( 274 = 1)"

bbox1 = draw.textbbox((0,0), text1, font) #gives a tuple (left,top,right, bottom),the actual orientation of the text if it on the
bbox2 = draw.textbbox((0,0), text2, font)  #image.Still no change.

x1 = bbox1[2] - bbox1[0] # findout length of the text (right_ending_pixel - left_starting_pixel)
x2 = bbox2[2] - bbox2[0]

draw.text(( (img.width-x1)//2,10), text1, fill = "white", font = font) # actual edit on pic(postion,text,text_color,font)
draw.text(((img.width+20+(img2.width-x2)//2),10), text2, fill = "white", font = font)

sbs.save(f"{img_dir}/yo.png")


plt.figure(figsize=(10,5))  
plt.imshow(sbs)             
plt.axis("off")            
plt.show()
