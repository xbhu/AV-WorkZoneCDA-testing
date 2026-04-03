# -*- coding: utf-8 -*-
"""
Created on Mon Jul 22 13:24:50 2019

@author: qt7b6
"""

from matplotlib import pyplot as plt 
#import numpy as np
import pandas as pd
import seaborn as sns


data = pd.read_csv('test9_14.csv')

#plt.hist(data1['CTE'], bins=50,histtype = "stepfilled",color = 'blue',alpha=0.3, label = "Test1")
#plt.hist(data2['CTE'], bins=50,histtype = "stepfilled",color = 'green',alpha=0.3, label = 'Test2')
#plt.hist(data3['CTE'],bins=50,histtype = "stepfilled",color = 'red',alpha=0.3)

#plt.ylabel('Frequency')



sns.distplot(data['CTE_s1'],kde=True,bins=13)
sns.distplot(data['CTE_s2'],kde=True,bins=13)
sns.distplot(data['CTE_s3'],kde=True,bins=13)
sns.distplot(data['CTE_c1'],kde=True,bins=13)
sns.distplot(data['CTE_c2'],kde=True,bins=13)
sns.distplot(data['CTE_c3'],kde=True,bins=13)

#plt.legend(['Straightaway_Test1','Straightaway_Test2','Straightaway_Test3','Curve_Test1','Curve_Test2','Curve_Test3'])
plt.legend(['Tangent_Test1','Tangent_Test2','Tangent_Test3','Curve_Test1','Curve_Test2','Curve_Test3'])
plt.xlabel('Cross Track Error: Inches')
plt.title('(a): Following Accuracy Test')

plt.rcParams['figure.dpi'] = 500