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
# import nest_asyncio
# nest_asyncio.apply()


def getscheme(gender,age,occupation,caste):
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

    info = pd.read_csv('SCHEMES2.csv').iloc[:, 1:8]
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
    #scheme= g.V().and_(where(out("having").has("MIN_AGE","value",lte(age))).or_().where(out("having").has("MIN_AGE","value","None")),where(out("having").has("MAX_AGE","value",gte(age))).or_().where(out("having").has("MAX_AGE","value","None")),where(out("having").has("GENDER","value",gender)).or_().where(out("having").has("GENDER","value","None"))).values("value").toList()
    scheme=g.V().and_(where(out("having").has("MIN_AGE","value",lte(age))).or_().where(out("having").has("MIN_AGE","value","None")),where(out("having").has("Profession","value",regex(occupation))).or_().where(out("having").has("Profession","value","None")),where(out("having").has("Caste","value",regex(caste))).or_().where(out("having").has("Caste","value","None")),where(out("having").has("MAX_AGE","value",gte(age))).or_().where(out("having").has("MAX_AGE","value","None")),where(out("having").has("GENDER","value",gender)).or_().where(out("having").has("GENDER","value","None"))).values("value").toList()
    conn.close()
    print(scheme)
    return scheme
# vCount=g.V().count().next()
# print("The modern graph has %d vertices" % (vCount))
print(getscheme('None',34,'Farmer','None'))
