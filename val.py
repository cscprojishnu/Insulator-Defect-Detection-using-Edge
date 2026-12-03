git clone https://generated_token@github.com/Jashu1935/repo.git YOLO12-Custom


cd YOLO12-Custom


pip install numpy==1.26.4 scipy==1.13.1 scikit-learn==1.3.2 matplotlib==3.8.0 --force-reinstall


pip install -q -e .

yolo val \
model="/kaggle/working/YOLO12-Custom/ultralytics/cfg/models/yolo12.yaml"\
data="dataset.yaml" \
plots=True \
name=hybrid_model