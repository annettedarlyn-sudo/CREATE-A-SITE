import matplotlib.pyplot as plt
# list of data values 
x= [18.1,18.2,18.0,17.9,17.8,18.0,17.8,18.2,18.0,18.3,18.5,
    18.0,17.5,17.8,18.3,18.6,18.8,17.4,18.6,37.4,18.7,18.0,17.2,19.1]

#plot histogram using custom bin with edge color black border bars
plt.hist(x,edgecolor='black')
#label the title
plt.title('Histogram of the commute times')
#label the x= axis inclouding appropriate units
plt.xlabel('time(min)')
# label the y axis
plt.ylabel
plt.table("frequency")
#show the plot
plt.show()


