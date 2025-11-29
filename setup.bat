@echo off
echo =========================================================
echo K-Means Image Segmentation Setup
echo Authors: Gabriel Fernandes and Matheus Dornelles
echo =========================================================
echo.

echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo Checking installation...
python -c "import numpy; import PIL; print('✓ All dependencies installed successfully!')"

echo.
echo Setup complete! You can now run:
echo   python kmeans_segmentation.py    (Interactive mode)
echo   python demo_segmentation.py      (Demonstration mode)
echo.

pause