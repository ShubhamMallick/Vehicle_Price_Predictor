import sys
from PyQt5.QtWidgets import QApplication
from ui_enhanced import MainWindow
from model import PricePredictor

def main():
    app = QApplication(sys.argv)
    
    # Initialize predictor
    predictor = PricePredictor()
    
    # Create and show main window
    window = MainWindow(predictor)
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()