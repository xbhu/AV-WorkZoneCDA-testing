# -*- coding: utf-8 -*-
"""
Created on Mon Jul 22 10:07:00 2019

@author: qt7b6
"""

from matplotlib import pyplot as plt 
#import numpy as np
import pandas as pd
import seaborn as sns


data23 = pd.read_csv('test23.csv')

#plt.hist(data1['CTE'], bins=50,histtype = "stepfilled",color = 'blue',alpha=0.3, label = "Test1")
#plt.hist(data2['CTE'], bins=50,histtype = "stepfilled",color = 'green',alpha=0.3, label = 'Test2')
#plt.hist(data3['CTE'],bins=50,histtype = "stepfilled",color = 'red',alpha=0.3)

#plt.ylabel('Frequency')




sns.distplot(data23['CTE1-inches'],kde=True,bins=12)
sns.distplot(data23['CTE2-inches'],kde=True,bins=12)
sns.distplot(data23['CTE3-inches'],kde=True,bins=12)

plt.legend(['Test1','Test2','Test3'])
plt.xlabel('Cross Track Error: Inches')
plt.title('(b): Single V2V Radio Loss Test')
plt.rcParams['figure.dpi'] = 300