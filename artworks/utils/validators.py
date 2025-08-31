from PySide6.QtGui import QRegularExpressionValidator
from PySide6.QtCore import QRegularExpression

regex = QRegularExpression(r"^\d*\.?\d*$")
float_validator = QRegularExpressionValidator(regex)