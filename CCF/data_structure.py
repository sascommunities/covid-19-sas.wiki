# Python Program that Builds the programs for different uses: Public, SAS Development, CCF

from graphviz import Digraph
dot = Digraph(comment = 'Data Structure')#,strict=True)
dot.attr(rankdir='TD')

key='{<k0>Key Columns: | {<k1>ScenarioIndex | <k2>ScenarioUser | <k3>ScenarioSource}}'
idc='{<i0>Identifiers: | {<i1>ScenarioName | <i2>ScenarioNameUnique}}'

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
    #dot.edge('node7:f0','node'+str(i)+':i2',dir='none')
    if i<6:
        dot.edge('node'+str(i)+':k0','node'+str(i+1)+':k0',dir='none')

dot.node('node8','{'+key+' | '+idc+'}',shape='Mrecord')
dot.edge('node8:k1','node8:i2')
dot.edge('node8:k2','node8:i2')
dot.edge('node8:k3','node8:i2')
dot.edge('node8:i1','node8:i2')

# write the graphviz plot to an svg for inclusion in the /build/readme.md
dot.format = 'SVG'
dot.render('data_structure')