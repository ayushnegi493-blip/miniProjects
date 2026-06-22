import qrcode
# taking upi id as a input 
upi_id=input("Enter your upi id = ")

#upi://pay?pa=UPI_ID&pn=NAME&am=Amount&cu=CURRENCY&tn=MESSAGE

# defining the payment URL based on the UPI ID and  their payment app
#you can modify thes URLs based on the payment apps you want to support 

phonepe_url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
paytm_url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
google_pay_url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'

#create QR codes for each payment apps

phonepe_qr=qrcode.make(phonepe_url)
paytm_qr=qrcode.make(paytm_url)
google_pay_qr=qrcode.make(google_pay_url)

#save teh QR code to image file(optional)
phonepe_qr.save('phonepe_qr.png')
paytm_qr.save('paytm_qr.png')
google_pay_qr.save('google_pay_qr.png')

#display the QR codes(you may need to install PIL/PILLOW library)
phonepe_qr.show('phonepe_qr.png')
paytm_qr.show('paytm_qr.png')
google_pay_qr.show('google_pay_qr.png')







