import pandas as pd
import bs4
import requests
import spacy
from spacy import displacy

from spacy.matcher import Matcher
from spacy.tokens import Span
#
# import networkx as nx
#
# import matplotlib.pyplot as plt
# from tqdm import tqdm
#
# pd.set_option('display.max_colwidth', 200)
# # %matplotlib inline
#
# # !python -m spacy download en_core_web_md
#
# # nlp = spacy.load("en_core_web_sm")
#
# # importing excel file with the extension .csv
#
#
# info = pd.read_csv('C:/automated form/rasa_files/moodbot/actions/kg/list.csv')  # if the file is imported in colab
# # info = pd.read_csv('C:\Users\Dell\OneDrive\Desktop\list.csv') - if the file is accessed directly, copy paste the location inside the pd.read_csv('location')
#
# print(info)
#
# # seperating the details presented in the data
# from tqdm import tqdm
#
# schemes = []
# age = []
# gender = []
# add = []
# for i in (tqdm(info["NAME OF THE SCHEME"])):
#     schemes.append(i)
# for i in (tqdm(info["AGE ELIGIBILITY"])):
#     if i != 'nan':
#         age.append(i)
#     else:
#         age.append('None')
# for i in (tqdm(info["GENDER ELIGIBILITY"])):
#     if i != 'None':
#         gender.append(i)
#     else:
#         gender.append('male female')
# for i in (tqdm(info["ADDITIONAL ELIGIBILITY"])):
#     if i != 'nan':
#         add.append(i)
#     else:
#         add.append('None')
#
# # defining source nodes, destination nodes and their edge values
# source1 = [i for i in age]
# target1 = [i for i in schemes]
# gender1 = [i for i in gender]
# G = nx.read_gml("rasa_files\\gremlin\\apache-tinkerpop-gremlin-console-3.6.0\\graph.xml")
# def querygraph(sex,age1):
#     # age = 55
#     #
#     # gender = 'male'
#     gender=sex
#     age=int(age1)
#
#     if (gender == 'Female'):
#         g = ['Female', 'male female']
#     else:
#         g = ['male female']
#     lg = []
#     lgg = []
#     gl = []
#     # list(G.neighbors('Female'))
#     for i in g:
#         l = list(G.neighbors(i))
#         lg = lg + l
#     # print(lg)
#     # print(len(lg))
#     agelist = list(set(source1))
#     for i in agelist:
#         agel = list(i)
#         if ',' in agel:
#             agel.remove(',')
#
#         # print(agel)
#         if '>' and '<' in agel:
#             if (age > int(agel[1] + agel[2]) and age < int(agel[4] + agel[5])):
#                 gl.append(i)
#         elif '>' in agel:
#             if (age > int(agel[1] + agel[2])):
#                 gl.append(i)
#         elif '<' in agel:
#             if (age < int(agel[1] + agel[2])):
#                 gl.append(i)
#
#     for i in gl:
#         l = list(G.neighbors(i))
#         lgg = lgg + l
#     # print(lgg)
#     # print(len(lgg))
#     return list(set(lg) & set(lgg))
# #print(querygraph('male',56))
#
eng=pd.read_csv('C:/automated form/rasa_files/moodbot/actions/kg/SCHEMES2.csv').iloc[:,1:2]
kn=pd.read_csv('SCHEMES2k.csv').iloc[:,1:2]
mydict={}
for i in range(len(eng)-1):
    mydict[eng.iloc[i,0]]=kn.iloc[i,0]
    print(kn.iloc[i,0])
print(mydict)