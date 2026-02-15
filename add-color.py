#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
fname = sys.argv[1]
rgb = sys.argv[2]
inc = sys.argv[3] #the amount to increment the color component
lines = open(fname).readlines()
web = []
web.append("<html><head><style>")
colors = [()]#(style,r,g,b)
data = ()
for l in lines:
	cols = []
	if '</style>' in l:
		break
	l2 = l.rstrip()
	print(l2)
	if 'background-color' in l:
		s = l.split()
		style = s[0][1:]
		#print('style',style)
		col = l[l.find('(')+1 : l.find(')')]
		cols0 = col.split(',')
		start_index = l2.find('(')
		end_index = l2.find(')')
		if start_index != -1 and end_index != -1:
		    res = l2[start_index + 1:end_index]
		result = res.replace(',','')
		#print('result',result)
		cols0 = result.split()
		#print('cols0',cols0)
		cols.append(cols0[0])
		cols.append(cols0[1])
		cols.append(cols0[2])
		print('cols',cols)
		#if int(cols[0]) > int(cols[1]) and int(cols[0]) > int(cols[2]):
		if rgb == 'r':
			newcol = int(cols[0])+int(inc)
			data = (style,newcol,cols[1],cols[2])
		if rgb == 'g':
			newcol = int(cols[1])+int(inc)
			data = (style,cols[0],newcol,cols[2])
		if rgb == 'b':
			newcol = int(cols[2])+int(inc)
			data = (style,cols[0],cols[1],newcol)
		colors.append(data)
		print('data',data)
		#.c2 { background-color: rgb(92, 99, 115); }
		html = '.' + style +  '{ background-color: rgb(' + str(data[1]) + ',' + str(data[2]) + ',' + str(data[3]) + '); }'
		web.append(html)
web.append('</style></head>')
web.append('<body>')
web.append('<p>BLUES</p.>')
start = '<div class="'
two = '">class: '
three = ' rgb('
comma = ','
end = ')</div>'
for c in colors:
	if not c: continue
	#print('c', c)
	l = f"{start}{c[0]}{two}{c[0]}{three}{c[1]}{comma}{c[2]}{comma}{c[3]}{end}"
	web.append(l)
web.append('</body>')
web.append('</html>')

for l in web:
	print(l)
sys.exit()
