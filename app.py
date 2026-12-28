import os, secrets, sqlite3, hmac
from flask import Flask, request, jsonify, send_from_directory, abort
from PIL import Image, ImageOps
from io import BytesIO
app=Flask(__name__); app.config['MAX_CONTENT_LENGTH']=30*1024*1024
root=os.environ.get('DATA_DIR','data'); os.makedirs(root,exist_ok=True)
admin=os.environ.get('ADMIN_CODE','')
def auth(key):
 expected=admin
 if not expected or not hmac.compare_digest(request.headers.get('X-Code',''),expected): abort(403)
@app.get('/')
def home(): return send_from_directory('.', 'index.html')
@app.get('/api/photos')
def photos():
 return jsonify(sorted([x for x in os.listdir(root) if x.endswith('.jpg')],reverse=True))
@app.post('/api/photos')
def upload():
 import time
 files=request.files.getlist('photos'); saved=0
 for f in files[:10]:
  try:
   im=ImageOps.exif_transpose(Image.open(f.stream)); im.thumbnail((2400,2400)); im.convert('RGB').save(os.path.join(root,str(time.time_ns())+'-'+secrets.token_hex(6)+'.jpg'),quality=88); saved+=1
  except Exception: continue
 return jsonify(saved=saved)
@app.get('/api/photo/<name>')
def photo(name):
 return send_from_directory(root,name,mimetype='image/jpeg')
@app.delete('/api/photo/<name>')
def delete(name):
 auth('admin'); from werkzeug.utils import secure_filename
 if name!=secure_filename(name) or not name.endswith('.jpg'): abort(400)
 p=os.path.join(root,name)
 if os.path.isfile(p): os.remove(p)
 return jsonify(ok=True)
