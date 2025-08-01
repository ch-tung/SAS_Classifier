Installation:
0. Download all the files and put them in the same directory.

1. Install Python 3.9.13
https://www.python.org/downloads/release/python-3913/

2. In command line, "pip install -r requirements.txt"

Usage:

1. In command line, "python NNClassifier_m1_focalloss.py"

Notice:

1. The input data should be in two-columns format without header: the first column is q value in A^-1, and the second column is intensity in arbitrary unit.

2. The q-range of the input data should wider than 0.008 - 0.3 A^-1.

3. This classifier can only predict the following models:
	a. sphere (R from 20 to 1000 A)
	b. polysphere (R from 20 to 1000 A, Polydispersity from 0.01 to 0.05)
	c. cylinder (R from 20 to 1000 A, L from 20 to 1000 A)
	d. gaussian chain (Rg from 50 to 1000 A)
	e. mass/surface fractals (n from 1.00 to 4.00)

4. The overall accuracy for the above models is 97.7%. The individual accuracy are [10%, 83.2%, 99.5%, 82.6%, 62.2%].