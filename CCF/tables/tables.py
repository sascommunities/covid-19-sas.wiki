# Python Program that Builds the programs for different uses: Public, SAS Development, CCF

from graphviz import Digraph
import pandas as pd 

# read contents.csv to dataframe
contents = pd.read_csv("contents.csv") 

def url_escape(url):
    url_esc ={">":"&gt;", "&":"&amp;", "<":"&lt;"}
    #url_esc ={"&": "&#38;"}
    return "".join(url_esc.get(c,c) for c in url)

# group contents by table name (memname), iterate through each value, and create .svg for each
for memname, i in contents.groupby('MEMNAME'):
    dot = Digraph(comment = 'Table: '+memname,strict=True)
    dot.attr(rankdir='TD')
    dot.attr(label='Table: '+memname,labelloc='t')
    dot.format = 'SVG'
    record = '<<table border="0" cellspacing="0"><tr><td border="1">Position</td><td border="1">Name</td><td border="1">Label</td><td border="1">Type</td></tr>'
    # iterate over rows (row identified by index) of group (i dataframe)
    for index, row in i.iterrows():
        # create nodes for contents of memname: varnum, name, label, type+length+format=format
        record = record + '<tr><td border="1">'+str(row['VARNUM'])+'</td>'
        record = record + '<td border="1">'+row['NAME']+'</td>'
        if str(row['LABEL']) != 'nan':
            label = url_escape(row['LABEL'])
            record = record + '<td border="1">'+label+'</td>'
        else:
            record = record + '<td border="1"></td>'
        if row['FORMAT']=='DATE':
            record = record + '<td border="1">'+'Date'+'</td></tr>'
        elif row['TYPE']==1:
            record = record + '<td border="1">'+'Numeric'+'</td></tr>'
        else:
            record = record + '<td border="1">'+'Character'+'</td></tr>'
            #record = record + '<td border="1"></td></tr>'
    record = record + '</table>>'
    dot.node('node1', label=record.strip('\"'), shape='none')
    dot.render('table_'+memname)
