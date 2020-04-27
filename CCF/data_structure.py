# Python Program that Builds the programs for different uses: Public, SAS Development, CCF

from graphviz import Digraph
dot = Digraph(comment = 'Data Structure',strict=True)
dot.attr(rankdir='LR')


key='|<f1>Column: ScenarioIndex|<f2>Column: ScenarioUser|<f3>Column: ScenarioSource'

dot.node('node1','Macro: %EasyRun',shape='diamond')
dot.node('node2','<f0>Table: INPUTS'+key,shape='record')
dot.node('node3','<f0>Table: SCENARIOS'+key,shape='record')
dot.node('node4','<f0>Table: MODEL_FINAL'+key,shape='record')
dot.node('node5','<f0>Table: FIT_INPUT',shape='record')
dot.node('node6','<f0>Table: FIT_PARMS'+key,shape='record')
dot.node('node7','<f0>Table: FIT_PRED'+key,shape='record')

dot.edge('node1','node2')
dot.edge('node1','node3')
dot.edge('node1','node4')
dot.edge('node1','node5')
dot.edge('node1','node6')
dot.edge('node1','node7')





# write the graphviz plot to an svg for inclusion in the /build/readme.md
dot.format = 'SVG'
dot.render('data_structure')