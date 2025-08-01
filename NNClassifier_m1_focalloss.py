from PyQt5.QtWidgets import QDialog, QApplication, QFileDialog
from NNgui import Ui_Form
import numpy as np
import scipy, sys, os
import tensorflow as tf
import tensorflow_addons as tfa

class AppWindow(QDialog):
	def __init__(self):
		super().__init__()
		self.ui = Ui_Form()
		self.ui.setupUi(self)
		self.cwd = os.getcwd()
		self.classifier_dict = {'0': 'sphere', '1': 'polysphere', '2': 'cylinder', '3': 'gaussian chain', '4': 'fractals'}
		self.m1 = tf.keras.models.load_model('m1_focalloss.h5')
		self.ui.pushButton.clicked.connect(self.pushButton_Click)
		self.ui.pushButton_2.clicked.connect(self.pushButton_2_Click)		
		self.show()
	def pushButton_Click(self):
		sampleChoose, filetype = QFileDialog.getOpenFileName(self, "Select Data file", self.cwd, "TXT Files (*.txt)")
		self.ui.lineEdit.setText(sampleChoose)
	def pushButton_2_Click(self):
		data = np.loadtxt(self.ui.lineEdit.text())
		if data[:,0].min() > 0.008:
			self.ui.lineEdit_2.setText(f'The qmin should be smaller than 0.008 A^-1.')
			return
		if data[:,0].max() < 0.3:
			self.ui.lineEdit_2.setText(f'The qmax should be larger than 0.3 A^-1.')
			return
		f = scipy.interpolate.interp1d(data[:,0],data[:,1])
		interpolated_data = f(np.linspace(0.008,0.3,800))
		norm_interpolated_data = interpolated_data/interpolated_data.max()
		self.ui.lineEdit_2.setText(self.classifier_dict[str(np.argmax(self.m1.predict(norm_interpolated_data.reshape(1,-1))))])		

app = QApplication(sys.argv)
w = AppWindow()
w.show()
sys.exit(app.exec())