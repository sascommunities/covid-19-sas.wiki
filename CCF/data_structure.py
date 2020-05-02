# Python Program that Builds the programs for different uses: Public, SAS Development, CCF

from graphviz import Digraph
dot = Digraph(comment = 'Data Structure',strict=True)
dot.attr(rankdir='TD')


key='<f1>Key Columns: | ScenarioIndex | ScenarioUser | ScenarioSource'

dot.node('node0','<f0>Table: FIT_INPUT',shape='record')
dot.node('node1','Macro: %EasyRun',shape='diamond')
dot.node('node2','<f0>Table: INPUTS|'+key+'|<f2>Unique Row: Key Columns',shape='record')
dot.node('node3','<f0>Table: SCENARIOS|'+key+'|<f2>Unique Row: Key Columns + Stage, Name',shape='record')
dot.node('node4','<f0>Table: MODEL_FINAL|'+key+'|<f2>Unique Row: Key Columns + ModelType, Date',shape='record')
dot.node('node5','<f0>Table: FIT_PARMS|'+key+'|<f2>Unique Row: Key Columns',shape='record')
dot.node('node6','<f0>Table: FIT_PRED|'+key+'|<f2>Unique Row: Key Columns + ModelType, Type, Date',shape='record')

key='{<f1>Key Columns: | {ScenarioIndex | ScenarioUser | ScenarioSource}}'
idc='{Identifiers: | {ScenarioName | <f2>ScenarioNameUnique}}'

dot.node('node0','<f0>Table: FIT_INPUT',shape='record')
dot.node('node1','Macro: %EasyRun',shape='diamond')
dot.node('node2','{<f0>Table: INPUTS | {'+key+' | {Unique Row: | Key Columns} | '+idc+'}}',shape='record')
dot.node('node3','{<f0>Table: SCENARIOS | {'+key+' | {Unique Row: | {Key Columns | Stage}} | '+idc+'}}',shape='record')
dot.node('node4','{<f0>Table: MODEL_FINAL | {'+key+' | {Unique Row: | {Key Columns | ModelType}} | '+idc+'}}',shape='record')
dot.node('node5','{<f0>Table: FIT_PARMS | {'+key+' | {Unique Row: | Key Columns} | '+idc+'}}',shape='record')
dot.node('node6','{<f0>Table: FIT_PRED | {'+key+' | {Unique Row: | {Key Columns | ModelType}} | '+idc+'}}',shape='record')
#dot.node('node7','{<f0>ScenarioNameUnique | {ScenarioName + (ScenarioIndex-ScenarioUser-ScenarioSource)}}',shape='record')

dot.edge('node0:f0','node1')
for i in range(2,7):
    dot.edge('node1','node'+str(i)+':f0')
    #dot.edge('node'+str(i)+':f'+str(2),'node'+str(7)+':f'+str(0),dir='none')
    if i<6:
        dot.edge('node'+str(i)+':f'+str(1),'node'+str(i+1)+':f'+str(1),dir='none')

        


# write the graphviz plot to an svg for inclusion in the /build/readme.md
dot.format = 'SVG'
dot.render('data_structure')