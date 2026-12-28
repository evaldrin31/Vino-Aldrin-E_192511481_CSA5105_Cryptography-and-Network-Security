# Vino Aldrin E, 192511481
# makes data/scan.png: one slice of the MNI152 average brain (152 volunteers, no patient) with a simulated 9 mm lesion
# only needed to make the scan again: pip install nilearn
import os,nibabel,nilearn,numpy as np
from PIL import Image
f=os.path.join(os.path.dirname(nilearn.__file__),'datasets','data','mni_icbm152_t1_tal_nlin_sym_09a_converted.nii.gz')
s=np.asarray(nibabel.load(f).dataobj)[:,:,95].T[::-1,::-1].astype(float)   # nose at the top, left side of the patient on the right
scan=np.zeros((256,256)); y,x=(256-s.shape[0])//2,(256-s.shape[1])//2
scan[y:y+s.shape[0],x:x+s.shape[1]]=s
Y,X=np.mgrid[0:256,0:256]; d=np.hypot(X-153,Y-84)
scan-=12/(1+np.exp((d-4.5)/0.5))*(scan>0)   # 12 grey levels darker, 1 pixel = 1 mm
Image.fromarray(np.round(scan).astype(np.uint8)).save('data/scan.png')
