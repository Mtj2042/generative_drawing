"""'
NDI Sender example using py5canvas and NDIlib
To run you need to install the NDI SDK (system wide) on your machine from:
https://ndi.video/for-developers/ndi-sdk/
And then the ndi-python package with
pip install ndi-python
"""

from py5canvas import *

###################################################
import NDIlib as ndi


def setup_ndi(name="py5canvas NDI Sender"):
    """Create the NDI sender once. The sender is stored on the NDIlib
    module (which stays cached in sys.modules) so it survives sketch reloads.
    """
    print("Setting up NDI sender...")
    send = getattr(ndi, "_send", None)
    if send is None:
        if not ndi.initialize():
            print("Cannot initialize NDI")
        send_settings = ndi.SendCreate()
        send_settings.ndi_name = name
        ndi._send = ndi.send_create(send_settings)
        if ndi._send is None:
            print("Could not initialize NDI sender")


def send_ndi():
    if ndi._send is None:
        return
    img = get_image().convert("RGBA")
    video_frame = ndi.VideoFrameV2()
    video_frame.data = np.array(img, dtype=np.uint8)
    video_frame.FourCC = ndi.FOURCC_VIDEO_TYPE_RGBA
    ndi.send_send_video_v2(ndi._send, video_frame)



############################


def setup():
    create_canvas(256, 256)  # 1024, 1024) #512, 512)
    setup_ndi()


def draw():
    background(255)
    translate(center)
    rect_mode(CENTER)
    rotate(frame_count * 0.01)
    n = 20
    for i in range(n):
        w = remap(i, 0, n - 1, width, random(100))
        v = sin(frame_count * 100 + i * 10) * 0.7 + 0.2

        fill(v * 255, 100)
        # circle(0, 150, w)
        # circle(0, 150, w)
        # fill(v, 100)
        # rect(0, 150, w/random(1), w)

        circle(v, v, w/2)

    # Send frame via NDI
    send_ndi()


run()
