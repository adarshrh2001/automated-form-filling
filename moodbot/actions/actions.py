# This files contains your custom actions which can be used to run
# custom Python code.
#
# See this guide on how to implement these action:
# https://rasa.com/docs/rasa/custom-actions


# This is a simple example for a custom action which utters "Hello World!"
import re
from typing import Any, Text, Dict, List, Union

from rasa_sdk.forms import FormAction
import pdfrw
import codecs
from datetime import date
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
# from .kg.Untitled import
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import networkx as nx
from gremlin_python.process.anonymous_traversal import traversal
from gremlin_python.driver.driver_remote_connection import DriverRemoteConnection
from gremlin_python.process.graph_traversal import hasLabel, inV, in_, out, where
from gremlin_python.process.strategies import SubgraphStrategy
from gremlin_python import statics
from gremlin_python.process.anonymous_traversal import traversal
from gremlin_python.process.graph_traversal import __
from gremlin_python.process.strategies import *
from gremlin_python.driver.driver_remote_connection import DriverRemoteConnection
from gremlin_python.process.traversal import T, gte, lte, regex
from gremlin_python.process.traversal import Order
from gremlin_python.process.traversal import Cardinality
from gremlin_python.process.traversal import Column
from gremlin_python.process.traversal import Direction
from gremlin_python.process.traversal import Operator
from gremlin_python.process.traversal import P
from gremlin_python.process.traversal import Pop
from gremlin_python.process.traversal import Scope
from gremlin_python.process.traversal import Barrier
from gremlin_python.process.traversal import Bindings
from gremlin_python.process.traversal import WithOptions
from pip._vendor.distro import like
import nest_asyncio

nest_asyncio.apply()


def getscheme(gender, age, occupation, caste):
    statics.load_statics(globals())
    conn = DriverRemoteConnection('ws://127.0.0.1:8182/gremlin', 'g')
    g = traversal().withRemote(conn)
    ID = 0

    def createvertex(label, value):
        try:
            return g.addV(label).property('value', value).next()
        except:
            return g.addV(label).property('value', int(value)).next()


    def createdge(v1, v2, label):
        g.V(v1).addE(label).to(v2).iterate()

    def func(x):
        try:
            a = int(x)
            # print(type(a),a)
            return a
        except:
            return str(x)

    info = pd.read_csv('actions/kg/SCHEMES2.csv').iloc[:, 1:8]
    info = info.dropna()

    info['MAX_AGE'] = info['MAX_AGE'].apply(lambda x: func(x))
    info['MIN_AGE'] = info['MIN_AGE'].apply(lambda x: func(x))
    labels = list(info.columns)[1:]
    # print(labels)
    for i in range(len(info)):
        try:
            v1 = g.V().has('value', info.iloc[i, 0]).next()

            ID = ID + 1
        except:
            v1 = createvertex('Scheme', info.iloc[i, 0])
        for j in labels:
            try:
                v2 = g.V().hasLabel(j).has('value', info.loc[i, j]).next()
                # print(v2)

                ID = ID + 1
            except:
                try:
                    v2 = g.V().hasLabel(j).has('value', int(info.loc[i, j])).next()
                except:
                    v2 = createvertex(j, info.loc[i, j])
                # v2=createvertex(j,info.loc[i,j])
                # print(v2)
            try:

                g.V(v1).outE().where(inV().is_(v2)).next()
            except:

                createdge(v1, v2, 'having')

            # print(i,j,info.loc[i,j])
    # scheme= g.V().and_(where(out("having").has("MIN_AGE","value",lte(age))).or_().where(out("having").has("MIN_AGE","value","None")),where(out("having").has("MAX_AGE","value",gte(age))).or_().where(out("having").has("MAX_AGE","value","None")),where(out("having").has("GENDER","value",gender)).or_().where(out("having").has("GENDER","value","None"))).values("value").toList()
    
    #scheme = g.V().and_(where(out("having").has("MIN_AGE", "value", lte(age))).or_().where(
        #out("having").has("MIN_AGE", "value", "None")),
                        #where(out("having").has("Profession", "value", regex(occupation))).or_().where(
                            #out("having").has("Profession", "value", "None")),
                        #where(out("having").has("Caste", "value", regex(caste))).or_().where(
                            #out("having").has("Caste", "value", "None")),
                        #where(out("having").has("MAX_AGE", "value", gte(age))).or_().where(
                            #out("having").has("MAX_AGE", "value", "None")),
                        #where(out("having").has("GENDER", "value", gender)).or_().where(
                            #out("having").has("GENDER", "value", "None"))).values("value").toList()
    
    scheme = g.V().and_(where(out("having").has("MIN_AGE", "value", lte(age))).or_().where(
        out("having").has("MIN_AGE", "value", "None")),
                        where(out("having").has("Profession", "value", regex(occupation))),
                        where(out("having").has("Caste", "value", regex(caste))).or_().where(
                            out("having").has("Caste", "value", "None")),
                        where(out("having").has("MAX_AGE", "value", gte(age))).or_().where(
                            out("having").has("MAX_AGE", "value", "None")),
                        where(out("having").has("GENDER", "value", gender)).or_().where(
                            out("having").has("GENDER", "value", "None"))).values("value").toList()
    conn.close()

    return scheme


#
#
kannada_to_eng = {
    'ಪರಿಶಿಷ್ಟ ಜಾತಿ': 'SC', 'ಪರಿಶಿಷ್ಟ ಪಂಗಡ': 'ST', 'ಹಿಂದುಳಿದ ವರ್ಗಗಳು': 'Backward Classes', 'ಸಮಗರ್': 'Samagar',
    'ಮಾದರ್': ' Madar', 'ಧೋರ': 'Dhora', 'ಮೋಚಿ': 'Mochi', 'ಸಾಮಾನ್ಯ ವರ್ಗ': 'None',
    'Pradhan Mantri Jan Dhan Yojana(PMJDY)': 'ಪ್ರಧಾನ ಮಂತ್ರಿ ಜನ್ ಧನ್ ಯೋಜನೆ (PMJDY) , ಪ್ರಧಾನ ಮಂತ್ರಿ ಜನ್-ಧನ್ ಯೋಜನೆ (PMJDY) ಹಣಕಾಸಿನ ಸೇವೆಗಳಿಗೆ ಪ್ರವೇಶವನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಲು ಹಣಕಾಸು ಸೇರ್ಪಡೆಗಾಗಿ ರಾಷ್ಟ್ರೀಯ ಮಿಷನ್ ಆಗಿದೆ, ಅವುಗಳೆಂದರೆ, ಮೂಲಭೂತ ಉಳಿತಾಯ ಮತ್ತು ಠೇವಣಿ ಖಾತೆಗಳು, ಹಣ ರವಾನೆ, ಕ್ರೆಡಿಟ್, ವಿಮೆ, ಕೈಗೆಟುಕುವ ರೀತಿಯಲ್ಲಿ ಪಿಂಚಣಿ. ಯೋಜನೆಯಡಿಯಲ್ಲಿ, ಬೇರಾವುದೇ ಖಾತೆಯನ್ನು ಹೊಂದಿರದ ವ್ಯಕ್ತಿಗಳು ಯಾವುದೇ ಬ್ಯಾಂಕ್ ಶಾಖೆ ಅಥವಾ ವ್ಯಾಪಾರ ವರದಿಗಾರ (ಬ್ಯಾಂಕ್ ಮಿತ್ರ) ಔಟ್‌ಲೆಟ್‌ನಲ್ಲಿ ಮೂಲ ಉಳಿತಾಯ ಬ್ಯಾಂಕ್ ಠೇವಣಿ (BSBD) ಖಾತೆಯನ್ನು ತೆರೆಯಬಹುದು.',
    'Cent Kalyani Scheme (loan scheme)': 'ಸೆಂಟ್ ಕಲ್ಯಾಣಿ ಯೋಜನೆ (ಸಾಲ ಯೋಜನೆ) , ಈ ಯೋಜನೆಯು ಹೊಸ ಯೋಜನೆಯನ್ನು ಪ್ರಾರಂಭಿಸಲು ಅಥವಾ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಘಟಕವನ್ನು ವಿಸ್ತರಿಸಲು ಅಥವಾ ಮಾರ್ಡನೈಸ್ ಮಾಡಲು ಮಹಿಳೆಯರ ಸಬಲೀಕರಣವನ್ನು ಕಲ್ಪಿಸುತ್ತದೆ. ಈ ಯೋಜನೆಯು ಬಂಡವಾಳ ವೆಚ್ಚದ ರೂಪದಲ್ಲಿ (ಸ್ಥಾವರ/ಯಂತ್ರೋಪಕರಣಗಳು) ಸಹಾಯವನ್ನು ಒದಗಿಸುತ್ತದೆ ಮತ್ತು ದಿನನಿತ್ಯದ ವೆಚ್ಚವನ್ನು (ಕೆಲಸದ ಬಂಡವಾಳ) ಪೂರೈಸುತ್ತದೆ. ಈ ಯೋಜನೆಯನ್ನು ಸೆಂಟ್ರಲ್ ಬ್ಯಾಂಕ್ ಆಫ್ ಇಂಡಿಯಾ ಒದಗಿಸಿದೆ.',
    'Pradhan mantri Fasal Bima yojana': 'ಪ್ರಧಾನ ಮಂತ್ರಿ ಫಸಲ್ ಬಿಮಾ ಯೋಜನೆ , ರೈತರ ಮೇಲಿನ ವಿಮಾ ಕಂತುಗಳ ಹೊರೆಯನ್ನು ಕಡಿಮೆ ಮಾಡುವುದು ಮತ್ತು ಕ್ಲೈಮ್‌ಗಳ ಆರಂಭಿಕ ಇತ್ಯರ್ಥವನ್ನು ಖಚಿತಪಡಿಸುವುದು ಉಪಕ್ರಮದ ಪ್ರಾಥಮಿಕ ಗುರಿಯಾಗಿದೆ',
    'Rani Laxmi Bai Pension scheme': ' ರಾಣಿ ಲಕ್ಷ್ಮಿ ಬಾಯಿ ಪಿಂಚಣಿ ಯೋಜನೆ , ಬಡತನ ರೇಖೆಗಿಂತ ಕೆಳಗಿರುವ ಕುಟುಂಬಗಳಿಗೆ ಆರ್ಥಿಕ ನೆರವು ನೀಡುವುದು ಈ ಯೋಜನೆಯ ಉದ್ದೇಶವಾಗಿದೆ ಮತ್ತು ಅವರು ಕೇಂದ್ರ ಸರ್ಕಾರದಿಂದ ಪಟ್ಟಿ ಮಾಡಿಲ್ಲ. ಬಿಪಿಎಲ್ ಪಟ್ಟಿಯಲ್ಲಿ ಮತ್ತು ಬಿಪಿಎಲ್ ಪಡಿತರ ಚೀಟಿ, ಅಂತ್ಯೋದಯ ಯೋಜನೆ, ವೃದ್ಧಾಪ್ಯ ವೇತನ, ವಿಧವಾ ಪಿಂಚಣಿ, ಅಂಗವಿಕಲರ ಪಿಂಚಣಿ ಮತ್ತು ಇತರ ಯಾವುದೇ ಯೋಜನೆಗಳ ಪ್ರಯೋಜನಗಳನ್ನು ಪಡೆಯುತ್ತಿಲ್ಲ.',
    'Indira Gandhi National Widow pension scheme': 'ಇಂದಿರಾ ಗಾಂಧಿ ರಾಷ್ಟ್ರೀಯ ವಿಧವಾ ಪಿಂಚಣಿ ಯೋಜನೆ , ಈ ಯೋಜನೆಯ ಉದ್ದೇಶವು ಬಡತನ ರೇಖೆಗಿಂತ ಕೆಳಗಿರುವ (ಬಿಪಿಎಲ್) ವಿಧವೆಯರಿಗೆ ಗೌರವಯುತ ಜೀವನ ಆರ್ಥಿಕ ಸಹಾಯವನ್ನು ಒದಗಿಸುವುದಾಗಿದೆ.ಫಲಾನುಭವಿಗಳ ಅರ್ಹತೆ: 40 ರಿಂದ 79 ವರ್ಷ ವಯಸ್ಸಿನ ವಿಧವೆಯರು.ಯೋಜನೆಯಡಿ ಪ್ರಯೋಜನಗಳು: ರೂ. ತಿಂಗಳಿಗೆ 350 (ಕೇಂದ್ರ ಕೊಡುಗೆ - ರೂ. 300, ರಾಜ್ಯ ಕೊಡುಗೆ - ರೂ. 50)'
    , 'Soil Health Card Scheme': 'ಮಣ್ಣಿನ ಆರೋಗ್ಯ ಕಾರ್ಡ್ ಯೋಜನೆ, ಈ ಯೋಜನೆಯಡಿಯಲ್ಲಿ, ಸರ್ಕಾರವು ರೈತರಿಗೆ ಮಣ್ಣಿನ ಕಾರ್ಡ್‌ಗಳನ್ನು ವಿತರಿಸಲು ಯೋಜಿಸಿದೆ, ಇದು ರೈತರಿಗೆ ಇನ್‌ಪುಟ್‌ಗಳ ವಿವೇಚನಾಶೀಲ ಬಳಕೆಯ ಮೂಲಕ ಉತ್ಪಾದಕತೆಯನ್ನು ಸುಧಾರಿಸಲು ರೈತರಿಗೆ ಸಹಾಯ ಮಾಡಲು ವೈಯಕ್ತಿಕ ಫಾರ್ಮ್‌ಗಳಿಗೆ ಅಗತ್ಯವಿರುವ ಪೋಷಕಾಂಶಗಳು ಮತ್ತು ರಸಗೊಬ್ಬರಗಳ ಬೆಳೆವಾರು ಶಿಫಾರಸುಗಳನ್ನು ಹೊಂದಿರುತ್ತದೆ.', 'Krishi Amdani Bima Yojana': 'ಕೃಷಿ ಅಮ್ದಾನಿ ಬಿಮಾ ಯೋಜನೆ , ರಾಷ್ಟ್ರೀಯ ಕೃಷಿ ಬಿಮಾ ಯೋಜನೆಯು ರಾಷ್ಟ್ರೀಕೃತ ಬ್ಯಾಂಕಿನಿಂದ ತಮ್ಮ ಹೊಲಗಳು ಮತ್ತು ಸಸ್ಯವರ್ಗಕ್ಕಾಗಿ ಇನ್ನೂ ಸಾಲ ಪಡೆಯದ ಜನರಿಗೆ ಮುಕ್ತ ಯೋಜನೆಯಾಗಿದೆ. ಆದಾಗ್ಯೂ, ಈ ಯೋಜನೆಯು ವಿಮಾ ರಕ್ಷಣೆಯಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವುದರಿಂದ ಮತ್ತು ರೈತರ ಸಸ್ಯಗಳನ್ನು ಒಳಗೊಳ್ಳುವುದರಿಂದ ಸಾಲ ಪಡೆದ ರೈತರಿಗೆ ಕಡ್ಡಾಯ ಯೋಜನೆಯಾಗಿದೆ.',
    'Mahatma Jyotiba Phule Jan Arogya Yojana (MJPJAY)': 'ಮಹಾತ್ಮಾ ಜ್ಯೋತಿಬಾ ಫುಲೆ ಜನ ಆರೋಗ್ಯ ಯೋಜನೆ (MJPJAY) , ಇದು ಮಹಾರಾಷ್ಟ್ರ ಸರ್ಕಾರದ ಪ್ರಮುಖ ಆರೋಗ್ಯ ವಿಮಾ ಯೋಜನೆಯಾಗಿದೆ. ಈ ಯೋಜನೆಯು ಸರ್ಕಾರಿ ಮತ್ತು ಖಾಸಗಿ ವಲಯದ ಸೇವಾ ಪೂರೈಕೆದಾರರ ಜಾಲದ ಮೂಲಕ ಗುರುತಿಸಲಾದ ರೋಗಗಳಿಗೆ ಅಂತ್ಯದವರೆಗೆ ನಗದು ರಹಿತ ಸೇವೆಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.',
    'Pradhan Mantri Vaya Vandana Yojana (PMVVY)': 'ಪ್ರಧಾನ ಮಂತ್ರಿ ವಯ ವಂದನಾ ಯೋಜನೆ (PMVVY) , ಹಿರಿಯ ನಾಗರಿಕರಿಗೆ ಸಾಮಾಜಿಕ ಭದ್ರತೆಯನ್ನು ಒದಗಿಸುವ ಉದ್ದೇಶದಿಂದ ಮತ್ತು ಭವಿಷ್ಯದಲ್ಲಿ ಪ್ರತಿಕೂಲ ಮಾರುಕಟ್ಟೆ ಪರಿಸ್ಥಿತಿಗಳಿಂದಾಗಿ ಬಡ್ಡಿ ಆದಾಯದಲ್ಲಿ ಕುಸಿತವಾಗದಂತೆ ವೃದ್ಧರನ್ನು ರಕ್ಷಿಸುವ ಉದ್ದೇಶದಿಂದ ಈ ಯೋಜನೆಯನ್ನು ಪ್ರಾರಂಭಿಸಲಾಯಿತು.',
    'Atal Pension Yojana': 'ಅಟಲ್ ಪಿಂಚಣಿ ಯೋಜನೆ, ಇದು ಭಾರತದ ನಾಗರಿಕರಿಗೆ ಪಿಂಚಣಿ ಯೋಜನೆಯಾಗಿದೆ ಮತ್ತು ಇದು ಅಸಂಘಟಿತ ವಲಯದ ಕಾರ್ಮಿಕರ ಮೇಲೆ ಕೇಂದ್ರೀಕರಿಸಿದೆ. ಎಪಿವೈ ಅಡಿಯಲ್ಲಿ, ಚಂದಾದಾರರ ಕೊಡುಗೆಗಳ ಆಧಾರದ ಮೇಲೆ 60 ವರ್ಷ ವಯಸ್ಸಿನಲ್ಲಿ 1,000/- ಅಥವಾ 2,000/- ಅಥವಾ 3,000/- ಅಥವಾ ತಿಂಗಳಿಗೆ 4,000 ಅಥವಾ 5,000/- ಗಳ ಖಾತರಿಯ ಕನಿಷ್ಠ ಪಿಂಚಣಿಯನ್ನು ನೀಡಲಾಗುತ್ತದೆ. ಭಾರತದ ಯಾವುದೇ ನಾಗರಿಕನು ಎಪಿವೈ ಯೋಜನೆಗೆ ಸೇರಬಹುದು. ',
    'Pradhan Mantri Suraksha Bima Yojana(accident insurance)': 'ಪ್ರಧಾನ ಮಂತ್ರಿ ಸುರಕ್ಷಾ ಬಿಮಾ ಯೋಜನೆ (ಅಪಘಾತ ವಿಮೆ),  ಇದು ಭಾರತ ಸರ್ಕಾರವು ಪ್ರಾರಂಭಿಸಿದ ಅಪಘಾತ ವಿಮಾ ಯೋಜನೆಯಾಗಿದೆ. ಇದನ್ನು ಪಿಎಂ ರೂ. 12 ವಿಮಾ ಯೋಜನೆ ಎಂದೂ ಕರೆಯಲಾಗುತ್ತದೆ. ಸಾಮಾಜಿಕ ಭದ್ರತಾ ಯೋಜನೆಯನ್ನು ಕಡಿಮೆ ಆದಾಯದ ವರ್ಗಕ್ಕೆ ಸೇರಿದ ಜನರ ಕಡೆಗೆ ನಿರ್ದೇಶಿಸಲಾಗಿದೆ.',
    'Pradhan Mantri Jeevan Jyoti Bima (life insurance)': 'ಪ್ರಧಾನ ಮಂತ್ರಿ ಜೀವನ್ ಜ್ಯೋತಿ ಬಿಮಾ (ಜೀವ ವಿಮೆ), ಪಿಎಂಜೆಜೆಬಿವೈ ಬ್ಯಾಂಕ್ ಖಾತೆಯನ್ನು ಹೊಂದಿರುವ 18 ರಿಂದ 50 ವರ್ಷ ವಯಸ್ಸಿನ ಜನರಿಗೆ ಲಭ್ಯವಿದೆ, ಅವರು ಸ್ವಯಂ-ಡೆಬಿಟ್ಗೆ ಸೇರಲು / ಸಕ್ರಿಯಗೊಳಿಸಲು ತಮ್ಮ ಸಮ್ಮತಿಯನ್ನು ನೀಡುತ್ತಾರೆ. ಬ್ಯಾಂಕ್ ಖಾತೆಗೆ ಆಧಾರ್ ಪ್ರಾಥಮಿಕ ಕೆವೈಸಿಯಾಗಿದೆ. 2 ಲಕ್ಷ ರೂ.ಗಳ ಜೀವಿತಾವಧಿಯು ಜೂನ್ 1 ರಿಂದ ಮೇ 31 ರವರೆಗೆ ಒಂದು ವರ್ಷದ ಅವಧಿಗೆ ಇರುತ್ತದೆ ಮತ್ತು ಇದು ನವೀಕರಿಸಲ್ಪಡುತ್ತದೆ. ಯಾವುದೇ ಕಾರಣದಿಂದ ವಿಮಾದಾರನು ಮರಣಹೊಂದಿದರೆ, ಈ ಯೋಜನೆಯಡಿಯಲ್ಲಿ 2 ಲಕ್ಷ ರೂ.ಗಳ ರಿಸ್ಕ್ ಕವರೇಜ್ ಇರುತ್ತದೆ.',
    'Prime Ministers Employment Generation Programme': 'ಪ್ರಧಾನ ಮಂತ್ರಿಯವರ ಉದ್ಯೋಗ ಸೃಷ್ಟಿ ಕಾರ್ಯಕ್ರಮ, ಯಾವುದೇ ವ್ಯಕ್ತಿ, 18 ವರ್ಷಕ್ಕಿಂತ ಮೇಲ್ಪಟ್ಟವರು, ಉತ್ಪಾದನಾ ವಲಯದಲ್ಲಿ 10 ಲಕ್ಷ ರೂ.ಗಿಂತ ಹೆಚ್ಚಿನ ವೆಚ್ಚದ ಮತ್ತು ವ್ಯಾಪಾರ / ಸೇವಾ ವಲಯದಲ್ಲಿ 5 ಲಕ್ಷ ರೂ.ಗಿಂತ ಹೆಚ್ಚಿನ ವೆಚ್ಚದ ಯೋಜನೆಗಳಿಗೆ ಕನಿಷ್ಠ 8 ನೇ ತರಗತಿಯ ಪಾಸ್ ಈ ಯೋಜನೆಗೆ ಅರ್ಜಿ ಸಲ್ಲಿಸಬಹುದು. ಪಿಎಂಇಜಿಪಿ ಅಡಿಯಲ್ಲಿ ಹೊಸ ಯೋಜನೆಗಳನ್ನು ಮಾತ್ರ ಮಂಜೂರಾತಿಗಾಗಿ ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ. ',
    'Kisan Credit Card Scheme': 'ಕಿಸಾನ್ ಕ್ರೆಡಿಟ್ ಕಾರ್ಡ್ ಯೋಜನೆ,ಈ ಯೋಜನೆಯ ಉದ್ದೇಶಗಳು: ಅಗ್ಗದ ಬಡ್ಡಿದರದಲ್ಲಿ ರೈತರಿಗೆ ಬ್ಯಾಂಕಿಂಗ್ ವ್ಯವಸ್ಥೆಯಿಂದ ಸಾಕಷ್ಟು ಮತ್ತು ಸಕಾಲಿಕ ಸಾಲ ಬೆಂಬಲವನ್ನು ಒದಗಿಸುವುದು.ಆವಶ್ಯಕತೆಯ ಸಮಯದಲ್ಲಿ ಸಾಲವನ್ನು ಒದಗಿಸುವುದು. ಸುಗ್ಗಿಯ ನಂತರದ ವೆಚ್ಚಗಳನ್ನು ಬೆಂಬಲಿಸಲು. ಕೃಷಿ ಸ್ವತ್ತುಗಳು ಮತ್ತು ಕೃಷಿಗೆ ಸಂಬಂಧಿಸಿದ ಚಟುವಟಿಕೆಗಳ ನಿರ್ವಹಣೆಗಾಗಿ ದುಡಿಯುವ ಬಂಡವಾಳವನ್ನು ಒದಗಿಸುವುದು.', 'Deendayal Antyodaya Yojana': 'ದೀನದಯಾಳ್ ಅಂತ್ಯೋದಯ ಯೋಜನೆ , ಕೌಶಲ್ಯ ಅಭಿವೃದ್ಧಿಯ ಮೂಲಕ ಸುಸ್ಥಿರ ಜೀವನೋಪಾಯದ ಅವಕಾಶಗಳನ್ನು ಹೆಚ್ಚಿಸುವ ಮೂಲಕ ನಗರದ ಬಡ ಜನರನ್ನು ಮೇಲೆತ್ತುವ ಗುರಿಯನ್ನು ಈ ಯೋಜನೆ ಹೊಂದಿದೆ. ',
    'Pradhan Mantri Mudra Yojana': 'ಪ್ರಧಾನ ಮಂತ್ರಿ ಮುದ್ರಾ ಯೋಜನೆ,ಇದು ಔಪಚಾರಿಕ ಹಣಕಾಸು ವ್ಯವಸ್ಥೆಗೆ ಅಂತಹ ಉದ್ಯಮಗಳನ್ನು ತರುವ ಮೂಲಕ ಮತ್ತು ಅವರಿಗೆ ಕೈಗೆಟುಕುವ ಸಾಲವನ್ನು ವಿಸ್ತರಿಸುವ ಮೂಲಕ "ಅನುದಾನರಹಿತರಿಗೆ ಧನಸಹಾಯ" ಮಾಡುವ ಭಾರತ ಸರ್ಕಾರದ ಪ್ರಮುಖ ಯೋಜನೆಯಾಗಿದೆ. ', 'Standup India Scheme': 'ಸ್ಟ್ಯಾಂಡಪ್ ಇಂಡಿಯಾ ಯೋಜನೆ , ಸ್ಟಾರ್ಟ್ಅಪ್ ಇಂಡಿಯಾ ಭಾರತ ಸರ್ಕಾರದ ಪ್ರಮುಖ ಉಪಕ್ರಮವಾಗಿದ್ದು, ಸ್ಟಾರ್ಟ್ಅಪ್ ವ್ಯವಹಾರಗಳ ಬೆಳವಣಿಗೆಗೆ ಅನುಕೂಲಕರವಾದ ಬಲವಾದ ಪರಿಸರ ವ್ಯವಸ್ಥೆಯನ್ನು ನಿರ್ಮಿಸಲು, ಸುಸ್ಥಿರ ಆರ್ಥಿಕ ಬೆಳವಣಿಗೆಗೆ ಚಾಲನೆ ನೀಡಲು ಮತ್ತು ದೊಡ್ಡ ಪ್ರಮಾಣದ ಉದ್ಯೋಗವನ್ನು ಸೃಷ್ಟಿಸಲು ಉದ್ದೇಶಿಸಿದೆ.',
    'National Pension Scheme': 'ರಾಷ್ಟ್ರೀಯ ಪಿಂಚಣಿ ಯೋಜನೆ , ಇದು ಎಲ್ಲಾ ಸರ್ಕಾರಿ ನೌಕರರಿಗೆ 2004 ರಲ್ಲಿ ಪ್ರಾರಂಭಿಸಲಾದ ಪಿಂಚಣಿ ಯೋಜನೆಯಾಗಿದೆ.  ಇದು ಸ್ವಯಂಪ್ರೇರಿತ ಮತ್ತು ದೀರ್ಘಕಾಲೀನ ನಿವೃತ್ತಿ ಯೋಜನೆಯಾಗಿದೆ.', 'Public Provident Fund account': 'ಸಾರ್ವಜನಿಕ ಭವಿಷ್ಯ ನಿಧಿ ಖಾತೆ , ಈ ಯೋಜನೆಯನ್ನು ದೀರ್ಘಕಾಲದವರೆಗೆ ನಿಯಮಿತವಾಗಿ ಹಣದ ಮೊತ್ತವನ್ನು ಬದಿಗಿಟ್ಟು ಅವರ ನಿವೃತ್ತಿಗಾಗಿ ಕಾರ್ಪಸ್ ಅನ್ನು ನಿರ್ಮಿಸಲು ಒಂದು ಸಾಧನವಾಗಿ ಬಳಸಲಾಗುತ್ತದೆ',
    'Senior Citizen Savings Scheme': 'ಹಿರಿಯ ನಾಗರಿಕರ ಉಳಿತಾಯ ಯೋಜನೆ', 'Sukanya Samriddhi Yojana': 'ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿ ಯೋಜನೆ , ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿ ಯೋಜನೆ (ಎಸ್ಎಸ್ವೈ) ಹೆಣ್ಣು ಮಕ್ಕಳ ಅನುಕೂಲಕ್ಕಾಗಿ ಸರ್ಕಾರಿ ಬೆಂಬಲಿತ ಸಣ್ಣ ಉಳಿತಾಯ ಯೋಜನೆಯಾಗಿದೆ. ಇದು ಬೇಟಿ ಬಚಾವೋ, ಬೇಟಿ ಪಡಾವೋ ಯೋಜನೆಯ ಒಂದು ಭಾಗವಾಗಿದೆ ಮತ್ತು 10 ವರ್ಷಕ್ಕಿಂತ ಕಡಿಮೆ ವಯಸ್ಸಿನ ಹೆಣ್ಣು ಮಗುವಿನ ಪೋಷಕರು ಇದನ್ನು ತೆರೆಯಬಹುದು. ಇದನ್ನು ನಿಯೋಜಿತ ಬ್ಯಾಂಕುಗಳು ಅಥವಾ ಅಂಚೆ ಕಚೇರಿಗಳಲ್ಲಿ ತೆರೆಯಬಹುದು. ',
    'Vriththi Protsaha Yojane': 'ವೃತ್ತಿ ಪ್ರೋತ್ಸಾಹ ಯೋಜನೆ', 'Swayam Udyoga Scheme': 'ಸ್ವಯಂ ಉದ್ಯೋಗ ಯೋಜನೆ',
    'DAIRY ENTREPRENEURHIP DEVELOPMENT SCHEME (DEDS)': 'ಡೈರಿ ಉದ್ಯಮಶೀಲತಾ ಅಭಿವೃದ್ಧಿ ಯೋಜನೆ (DEDS)',
    'LIDKAR Self Employment Scheme': 'ಲಿಡ್ಕರ್ ಸ್ವಯಂ ಉದ್ಯೋಗ ಯೋಜನೆ',
    'Aadhaar Self- Employment Scheme': ' ಆಧಾರ್ ಸ್ವಯಂ ಉದ್ಯೋಗ ಯೋಜನೆ', 'Chetana Scheme': 'ಚೇತನಾ ಯೋಜನೆ',
    'DhanaShree Scheme': 'ಧನಶ್ರೀ ಯೋಜನೆ', 'Udyongini Scheme (II)': 'ಉದ್ಯೋಗಿನಿ ಯೋಜನೆ (II)'
    , 'Udyongini Scheme (I)': 'ಉದ್ಯೋಗಿನಿ ಯೋಜನೆ (I)', 'Mahileyarigagi Pashu Sangopane': 'ಮಹಿಳೆಯರಿಗಾಗಿ ಪಶು ಸಂಗೋಪನೆ',
    'Pashubhagya Scheme': 'ಪಶುಭಾಗ್ಯ ಯೋಜನೆ',
    'Zero % / Two % Interest subsidy scheme': ' ಶೂನ್ಯ % / ಎರಡು% ಬಡ್ಡಿ ಸಬ್ಸಿಡಿ ಯೋಜನೆ',
    'Dr. B R Ambedkar Development Corporation –ISB Airavatha Scheme': 'ಡಾ. BR ಅಂಬೇಡ್ಕರ್ ಅಭಿವೃದ್ಧಿ ನಿಗಮ - ISB ಐರಾವತ ಯೋಜನೆ'
    ,
    'Dr. B R Ambedkar Development Corporation –ISB, Samrudhi Scheme': 'ಡಾ. BR ಅಂಬೇಡ್ಕರ್ ಅಭಿವೃದ್ಧಿ ನಿಗಮ - ISB, ಸಮೃದ್ಧಿ ಯೋಜನೆ',
    'Chaitanya Scheme': 'ಚೈತನ್ಯ ಯೋಜನೆ',
    'Chief Minister’s Employment Generation Program (CMEGP)': 'ಮುಖ್ಯಮಂತ್ರಿಗಳ ಉದ್ಯೋಗ ಸೃಷ್ಟಿ ಕಾರ್ಯಕ್ರಮ (CMEGP)',
    'Synd Mahila Shakti (Loan Scheme)': 'ಸಿಂಡ್ ಮಹಿಳಾ ಶಕ್ತಿ (ಸಾಲ ಯೋಜನೆ)',
    'MB Annapurna Loan Scheme': 'BMB ಅನ್ನಪೂರ್ಣ ಸಾಲ ಯೋಜನೆ', 'BMB Shringaar Loan Scheme': ' BMB ಶೃಂಗಾರ್ ಸಾಲ ಯೋಜನೆ',
    'ರೈತ': 'Farmer', 'ಮೀನುಗಾರ': 'Fishermen', 'ಮೀನುಹಿಡಿಯುವವನು': 'Fishermen', 'ಕೃಷಿ': 'Farmer',
    'ಲೈಂಗಿಕ ಕಾರ್ಯಕರ್ತರು': 'sex workers', 'ಚರ್ಮದ ಕುಶಲಕರ್ಮಿಗಳು': 'Unemployed Leather Artisans', 'ಉದ್ಯಮಿ': 'Entrepreneurs'}


# from .kg.gremlin import getscheme
# spacy.load('en_core_web_md')

class Form_Info(FormAction):
    def name(self) -> Text:
        return "Form_Info"

    @staticmethod
    def required_slots(tracker: "Tracker") -> List[Text]:
        return ["name", "age", "gender", "occupation", "caste"]

    def slot_mappings(self) -> Dict[Text, Union[Dict, List[Dict[Text, Any]]]]:
        return {
            "name": [self.from_entity(entity="name")],
            "age": [self.from_entity(entity="age")],
            "gender": [self.from_entity(entity="gender")],
            "occupation": [self.from_entity(entity="occupation")]
        }

    def submit(
            self,
            dispatcher: "CollectingDispatcher",
            tracker: "Tracker",
            domain: Dict[Text, Any],
    ) -> List[Dict]:
        if tracker.get_slot("gender") == 'ಹೆಣ್ಣು' or tracker.get_slot("gender") == 'ಹುಡುಗಿ':
            gender = 'Female'
        elif tracker.get_slot("gender") == 'ಮಂಗಳಮುಖಿ':
            gender = 'Transgender'
        else:
            gender = 'None'
        occupation = tracker.get_slot("occupation")
        occupation = [value for key, value in kannada_to_eng.items() if key.lower()[0:5] in occupation]
        if occupation == []:
            occupation = 'None'
        else:
            occupation = occupation[0]
        try:
            caste = [value for key, value in kannada_to_eng.items() if key.lower() in tracker.get_slot("caste")]
        except:
            caste = []

        if caste == []:
            caste = 'None'
        else:
            caste = caste[0]

        # schemes=getscheme(gender,tracker.get_slot("age"),occupation,caste)
        age = int(tracker.get_slot("age"))
        schemes = getscheme(gender, age, occupation, caste)
        # print(getscheme('None', 34, 'Farmers', 'SC'))
        # dispatcher.utter_message("Here are the information that you provided. Do you want to save it?\nName: {0},\nage: {1},\ngender: {2},\nOccupation: {3}".format(
        # tracker.get_slot("name"),
        # tracker.get_slot("age"),
        # tracker.get_slot("gender"),
        # tracker.get_slot("occupation"),
        #
        # ))
        dispatcher.utter_message(("ನಿಮಗೆ ಲಭ್ಯವಿರುವ ಯೋಜನೆಗಳು ಇಲ್ಲಿವೆ"))
        for i in schemes:
            dispatcher.utter_message(kannada_to_eng.get(i, " "))
        return []


class FillForm(Action):
    def name(self) -> Text:
        return "Fill_Form"

    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        formrequest = tracker.latest_message['text']
        formrequest = re.sub("\s", "", formrequest)
        dispatcher.utter_message('fillform'+formrequest)
        return []
