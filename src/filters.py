from PIL import ImageFilter

def edge_filter(img):
    return img.filter(ImageFilter.FIND_EDGES)
