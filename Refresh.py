import os
import win32com.client 
#for x in data['File'].unique():
    #print(x)
 
# Opening Excel software using the win32com 
File = win32com.client.Dispatch("Excel.Application") 
  
# Optional line to show the Excel software 
File.Visible = 1
  
# Opening your workbook 
def refreshing():

    dir_list = os.listdir("C:/Users/Asus/Documents/BTI Payments/Rev Share Merchants/2025 10/Merchant List")
    #for x in data['File'].unique():
    for x in dir_list:
        #Workbook = File.Workbooks.open(f"C:/Users/Asus/Documents/BTI Payments/Rev Share Statements/Base/{folder}/{x}") 
        Workbook = File.Workbooks.open(f"C:/Users/Asus/Documents/BTI Payments/Rev Share Merchants/2025 10/Merchant List/{x}") 
        
        # Refeshing all the shests 
        Workbook.RefreshAll() 
        
        # Saving the Workbook 
        Workbook.Save() 
        
        # Closing the Excel File 
        File.Quit() 

refreshing()