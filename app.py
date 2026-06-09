import random
import os
from datetime import datetime
import sys
from PyQt6 import QtWidgets
from PyQt6.QtCore import Qt, QEvent, QTimer,QDateTime
from main import Ui_MainWindow

class mainWindow(QtWidgets.QMainWindow,Ui_MainWindow):
	def __init__(self):
		super().__init__()
		self.setupUi(self)
		self.pole = self.get_pole()
		self.flag = sum(map(lambda x: x.count("*"), self.pole))
		self.label_2.setText(str(self.flag))
		self.game = [[" " for  _  in range(16)] for i in range(16)]
		self.buttons=[]
		for row in range(16):
			row_buttons=[]
			for col in range(16):
				btn=QtWidgets.QPushButton(str(self.game[row][col]))
				btn.setFixedSize(40, 40)
				btn.clicked.connect(lambda checked,r=row,c=col: self.click(r,c))
				btn.installEventFilter(self)
				self.gridLayout_2.addWidget(btn,row,col)
				row_buttons.append(btn)
			self.buttons.append(row_buttons)
		self.timer=QTimer()
		self.timer.timeout.connect(self.update_timer)
		self.current_timeeee=0
		self.timer.start(1000)

	def update_timer(self):
		self.current_timeeee+=1
		self.label.setText(str(f"{self.current_timeeee:03d} "))
	def eventFilter(self,watched,event):
		for i in self.buttons:
			for j in  i:
				if watched==j:
					if event.type()==QEvent.Type.MouseButtonPress:
						if event.button()==Qt.MouseButton.RightButton:
							if j.text()=="🚩":
								j.setText(" ")
								self.flag = self.flag + 1
								self.label_2.setText(str(self.flag))
							elif j.text() == " ":
								if self.flag > 0:
									j.setText("🚩")
									self.flag = self.flag-1
									self.label_2.setText(str(self.flag))
								return True


		return super().eventFilter(watched,event)
	
	def click(self,row,col):
		if self.pole[row][col]=="*":
			msg=QtWidgets.QMessageBox(self)
			msg.setWindowTitle("проигрышь")
			msg.setText("Вы промиграли.У вас есть желание отыграться??? Если да,то нажмите на 'ДА'")
			msg.setIcon(QtWidgets.QMessageBox.Icon.Question)
			msg.setStandardButtons(
				QtWidgets.QMessageBox.StandardButton.Yes | QtWidgets.QMessageBox.StandardButton.No
				)
			result=msg.exec()
			#играть заново
			if result==QtWidgets.QMessageBox.StandardButton.Yes:
				self.pole = self.get_pole()
				self.flag = sum(map(lambda x: x.count("*"), self.pole))
				self.label_2.setText(str(self.flag))
				self.current_timeeee=0
				self.label.setText("000")


				for i in self.buttons:
					for g in i:
						g.setText(" ")
			else:
				sys.exit(0)
		elif self.pole[row][col]==0:
			nulls = [(row, col)]

			while True:
				try:
					x, y = nulls[0]
				except:
					break

				self.buttons[x][y].setText("0")
				self.game[x][y]=0
				del nulls[0]

				if x != 0:
					if self.pole[x-1][y] == 0:
						if self.buttons[x-1][y].text() == " ":
							nulls.append((x-1, y))
				if y != 0:
					if self.pole[x][y-1] == 0:
						if self.buttons[x][y-1].text() == " ":
							nulls.append((x, y-1))
				if x != 0 and y != 0:
					if self.pole[x-1][y-1] == 0:
						if self.buttons[x-1][y-1].text() == " ":
							nulls.append((x-1, y-1))
				if x != 15 and y != 0:
					if self.pole[x+1][y-1] == 0:
						if self.buttons[x+1][y-1].text() == " ":
							nulls.append((x+1, y-1))
				if x != 15 and y != 15:
					if self.pole[x+1][y+1] == 0:
						if self.buttons[x+1][y+1].text() == " ":
							nulls.append((x+1, y+1))
				if x != 0 and y != 15:
					if self.pole[x-1][y+1] == 0:
						if self.buttons[x-1][y+1].text() == " ":
							nulls.append((x-1, y+1))
				if y != 15:
					if self.pole[x][y+1] == 0:
						if self.buttons[x][y+1].text() == " ":
							nulls.append((x, y+1))
				if x != 15:
					if self.pole[x+1][y] == 0:
						if self.buttons[x+1][y].text() == " ":
							nulls.append((x+1, y))
				
				
		else:
			self.buttons[row][col].setText(str(self.pole[row][col]))
			self.game[row][col]=self.pole[row][col]
			r=[x.text() for i in self.buttons for x in i]
			print (r)
			if " " in r:
				return  
			msg.setWindowTitle("WIN")
			msg.setText("Вы выграли.У вас есть желание сыграть ещё??? Если да,то нажмите на 'ДА'")
			msg.setIcon(QtWidgets.QMessageBox.Icon.Question)
			msg.setStandardButtons(
				QtWidgets.QMessageBox.StandardButton.Yes | QtWidgets.QMessageBox.StandardButton.No
				)
			result=msg.exec()
			#играть заново
			if result==QtWidgets.QMessageBox.StandardButton.Yes:
				self.pole = self.get_pole()
				self.flag = sum(map(lambda x: x.count("*"), self.pole))
				self.label_2.setText(str(self.flag))
				self.current_timeeee=0
				self.label.setText("000")


				for i in self.buttons:
					for g in i:
						g.setText(" ")
		
	def get_pole(self):
		res = []
		for i in range(16):
			row=[]
			for b in range(16):
				row.append(0)
			res.append(row)

		for i in range(40):
			rid=random.randint(0,15)
			stor=random.randint(0,15)
			res[rid][stor]="*"

		for x in range(16):
			for y in range(16):
				if res[x][y] != "*":
					if x != 0:
						if res[x-1][y] == "*":
							res[x][y] += 1

					if y != 0:
						if res[x][y-1] == "*":
							res[x][y] += 1

					if x != 0 and y != 0:
						if res[x-1][y-1] == "*":
							res[x][y] += 1

					if x != 15 and y != 0:
						if res[x+1][y-1] == "*":
							res[x][y] += 1

					if x != 15 and y != 15:
						if res[x+1][y+1] == "*":
							res[x][y] += 1

					if x != 0 and y != 15:
						if res[x-1][y+1] == "*":
							res[x][y] += 1
			
					if y != 15:
						if res[x][y+1] == "*":
							res[x][y] += 1

					if x != 15:
						if res[x+1][y] == "*":
							res[x][y] += 1


		return res

if __name__=="__main__":
	app=QtWidgets.QApplication	(sys.argv)
	Window=mainWindow()
	Window.show()
	sys.exit(app.exec())
