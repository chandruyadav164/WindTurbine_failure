#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Sep 28 15:45:26 2025

@author: chandrakanthpurra
"""
duplicate = wt.duplicated()
duplicate
 
from scipy import stats
import pylab
import matplotlib.pyplot as plt 
import numpy as np  
import seaborn as sns
import pandas as pd 
wt=pd.read_csv('/Users/chandrakanthpurra/.spyder-py3/autosave/wind turbine/Data_Set_csv.csv')
for col in wt.columns:
    if wt[col].dtype!='object':
        IQR=wt[col].quantile(0.75)-wt[col].quantile(0.25)
        print(col,IQR)
        lower_limit=wt[col].quantile(0.25)-(IQR*1.5)
        upper_limit=wt[col].quantile(0.75)+(IQR*1.5)
        print(col,lower_limit)
        print(col,upper_limit)
        wtf=np.where(wt[col]>upper_limit,True,np.where(wt[col]<lower_limit,True,False))
        print(wt)
        s=wt.loc[~(wtf)]
        print(s)

        wt[col]=np.where(wt[col]>upper_limit,upper_limit,np.where(wt[col]<lower_limit,lower_limit,wt[col]))
        sns.kdeplot(wt[col],fill=True)
        plt.show()

        
        plt.hist(wt[col],edgecolor='black',color='red')
        plt.show()


       
        
for a in s.columns:
    if s[a].dtypes !='object':
        print(a,'mean:',s[a].mean())
        print(a,'median:',s[a].median())
        print(a,'mode:',s[a].mode())
        
        
for a in s.columns:
    if s[a].dtypes !='object':
        print(a,'variance:',s[a].var())
        print(a,'standard deviation:',s[a].std())
        print(a,'range:',s[a].max()-s[a].min())
        

for a in s.columns:
    if s[a].dtypes !='object':
        print(a,'skewness:',s[a].skew())
        

for a in s.columns:
    if s[a].dtypes !='object':
        print(a,'kurtosis:',s[a].kurt())
        

for col in wt.columns:
    if wt[col].dtypes !='object':
        plt.hist(wt[col],edgecolor='black',color='red')
        plt.show()


for col in wt.columns:
    if  wt[col].dtypes !='object':
        sns.kdeplot(wt[col],fill=True)
        plt.show()


for col in wt.columns:
    if  wt[col].dtype!='object':
        sns.boxplot(wt[col])
        plt.show()
        
           
        
import pylab
for col in wt.columns:
    if wt[col].dtypes !='object':
        stats.probplot(wt[col],plot=pylab)
        plt.show()



for col in wt.columns:
    if wt[col].dtype != 'object':  
        sns.scatterplot(wt[col])
        plt.show()


wt=wt.corr(numeric_only=True)
for col in wt.columns:
    if wt[col].dtypes !='object':
        sns.heatmap(wt[[col]], annot = True, cmap = "coolwarm") 
        plt.show()





s=s.corr(numeric_only=True)
for a in s.columns:
    if s[a].dtypes !='object':
        sns.heatmap(s[[a]], annot = True, cmap = "coolwarm") 
        plt.show()




















