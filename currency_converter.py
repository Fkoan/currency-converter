from tkinter import *
from tkinter import ttk


class Converter:
	def __init__(self,root):
		self.root = root
		self.root.geometry("500x210")
		self.root.title("Currency converter")
		self.root.config(bg="#341a00")
		self.root.resizable(width="false",height="false")
		self.root.minsize(500,210)
		self.root.maxsize(500,210)

		try:
			self.root.iconbitmap("pics/my_nick_name.ico")
		except:
			pass
		self.currency()
		self.box_title()

	def compute(self):
		# ~ this function handles all the conversions
		self.to_label.grid(row=2, column=2, sticky=EW, pady=(70,0), ipadx=15, padx=(10,0))
		if self.clicked.get() == "USD to NGN":
			cut = (int(self.convert_entry.get()) * 1600)
			self.to_label.config(text="NGN " + str(cut))
			# ~ self.to_label.config(text=cut)
			# ~ self.convert_entry.delete(0, END)
		elif self.clicked.get() == "NGN to USD":
			cut = (int(self.convert_entry.get()) * 0.000625)
			self.to_label.config(text="USD " + str(cut))
			# ~ self.to_label.config(text=cut)
			# ~ self.convert_entry.delete(0, END)
		elif self.clicked.get() == "USD to EUR":
			cut = (int(self.convert_entry.get()) * 0.92)
			self.to_label.config(text="EUR " + str(cut))			
			# ~ self.to_label.config(text=cut)
			# ~ self.convert_entry.delete(0, END)		
		elif self.clicked.get() == "EUR to USD":
			cut = (int(self.convert_entry.get()) * 1.09)
			self.to_label.config(text="USD " + str(cut))			
			# ~ self.to_label.config(text=cut)
			# ~ self.convert_entry.delete(0, END)		
		elif self.clicked.get() == "USD to GBP":
			cut = (int(self.convert_entry.get()) * 0.78)
			self.to_label.config(text="GDP " + str(cut))
			# ~ self.to_label.config(text=cut)
			# ~ self.convert_entry.delete(0, END)		
		elif self.clicked.get() == "GBP to USD":
			cut = (int(self.convert_entry.get()) * 1.28)
			self.to_label.config(text="USD " + str(cut))
			# ~ self.to_label.config(text=cut)
			# ~ self.convert_entry.delete(0, END)		
		elif self.clicked.get() == "USD to JPY":
			cut = (int(self.convert_entry.get()) * 147)
			self.to_label.config(text="JPY " + str(cut))
			# ~ self.to_label.config(text=cut)
			# ~ self.convert_entry.delete(0, END)		
		elif self.clicked.get() == "JPY to USD":
			cut = (int(self.convert_entry.get()) * 0.0068)
			self.to_label.config(text="USD " + str(cut))
			# ~ self.to_label.config(text=cut)
			# ~ self.convert_entry.delete(0, END)		
		elif self.clicked.get() == "USD to CAD":
			cut = (int(self.convert_entry.get()) * 1.38)
			self.to_label.config(text="CAD " + str(cut))
			# ~ self.to_label.config(text=cut)
			# ~ self.convert_entry.delete(0, END)		
		elif self.clicked.get() == "CAD to USD":
			cut = (int(self.convert_entry.get()) * 0.72)
			self.to_label.config(text="USD " + str(cut))
			# ~ self.to_label.config(text=cut)
			# ~ self.convert_entry.delete(0, END)		
		elif self.clicked.get() == "USD to AUD":
			cut = (int(self.convert_entry.get()) * 1.52)
			self.to_label.config(text="AUD " + str(cut))
			# ~ self.to_label.config(text=cut)
			# ~ self.convert_entry.delete(0, END)
		elif self.clicked.get() == "AUD to USD":
			cut = (int(self.convert_entry.get()) * 0.66)
			self.to_label.config(text="USD " + str(cut))
			# ~ self.to_label.config(text=cut)
			# ~ self.convert_entry.delete(0, END)	
	
	def currency(self):
		# ~ this function holds all the common currencies
		options = [
			"USD to NGN",
			"NGN to USD",
			"USD to EUR",
			"EUR to USD",
			"USD to GBP",
			"GBP to USD",
			"USD to JPY",
			"JPY to USD",
			"USD to CAD",
			"CAD to USD",
			"USD to AUD",
			"AUD to USD"
		]

		self.clicked = StringVar()
		self.clicked.set(options[0])
		drop = OptionMenu(self.root, self.clicked, *options)
		drop.grid(row=1, column=1, stick=W, pady=(30,0), padx=(10,0))
		btn = Button(self.root, text="Convert", bg="#d02090", font=("Arial",12,"bold"), command=self.compute)
		btn.grid(row=2,column=1, sticky=W, pady=(70,0), ipadx=32, padx=(7,2))

	def box_title(self):
		box_label = Label(self.root, text="Currency Converter",fg="#de1a96",font=("Arial",14, "bold"))
		box_label.grid(row=0, column=0, columnspan=3, pady=(10,0), padx=(150,0), sticky=W)
		self.convert()

	def convert(self):
		convert_label = Label(self.root,text="Convert from",font=("Arial",12, "bold"))
		convert_label.grid(row=1, column=0, stick=W, pady=(30,0), padx=(10,0))
		self.convert_entry = Entry(self.root)
		self.convert_entry.grid(row=1, column=2, sticky=W, pady=(30,0), ipadx=17, padx=(10,0))
		self.to()

	def to(self):
		self.to_label = Label(self.root)
		# ~ self.to_entry = Entry(self.root)
		# ~ self.to_entry.grid(row=2,column=2, column=0, sticky=W, pady=(30,0), padx=(10,0))

if __name__ == "__main__":
	root = Tk()
	App = Converter(root)
	root.mainloop()
