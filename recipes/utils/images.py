def image_payload(request, img):
    if not img:
        return None
    return {
        "url": request.build_absolute_uri(img.file.url),
        "width": img.width,
        "height": img.height,
        "alt": img.title,
    }