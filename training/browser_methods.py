import time
from selenium import webdriver

opts = webdriver.EdgeOptions()
opts.add_experimental_option("detach", True)

c_drive = webdriver.Edge(opts)
#Launching the application
c_drive.get('https://www.myntra.com/')
time.sleep(2)

#To maximizing the browser window
c_drive.maximize_window()
time.sleep(2)

#To minimize the browser window
# c_drive.minimize_window()
# time.sleep(2)

#To go back()
c_drive.back()
time.sleep(2)

#To go forward
c_drive.forward()
time.sleep(2)

#To refresh the browser window
c_drive.refresh()

#current URL  #To access the url of the application
print(c_drive.current_url)

##title : it is a property gives the title of the page
print(c_drive.title)

#name : it gives the names of the browser it will give
print(c_drive.name)

# #Taking the screenshot of the page
# c_drive.save_screenshot('screenshot.png')

#To save in seperate locators
c_drive.save_screenshot(r"C:\Users\dheeraj\PycharmProjects\selenium_training\Screenshot\my_homepage.png")


#To close the browser
c_drive.close()
time.sleep(2)