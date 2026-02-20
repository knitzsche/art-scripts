#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
fname = sys.argv[1]
lines = open(fname).readlines()
web = []
# bluest
web.append('<html>')
web.append('<head>')
web.append('<style>')
styles = []
colors = []
blues = []
greens = []
reds = []
ties = []
for l in lines:
	l2 = ''
	if not l.startswith('/'):
		l2 = l.replace('.',".c") #gimp classes start with digit illegally
		l2 = l2.replace('color','background-color')
		l2 = l2.rstrip()
		style = l2.split()[0]
		styles.append(style[1:])
		col = l2.split('(')[1]
		col = col.split(')')[0]
		c = col.replace(" ", "")
		rgb = (int(c.split(',')[0]),int(c.split(',')[1]),int(c.split(',')[2]),style[1:])
		#print('line',l)
		#print('rgb',rgb[0],rgb[1],rgb[2])
		if rgb[0] >= rgb[1] and rgb[0]>= rgb[2]:
			reds.append(rgb)
			#print("red found",rgb)
		elif rgb[1] >= rgb[0] and rgb[1] >= rgb[2]:
			greens.append(rgb)
			#print("green found",rgb[0],rgb[1],rgb[2],rgb[3])
		elif rgb[2] >= rgb[0] and rgb[2] >= rgb[1]:
			blues.append(rgb)
			#print("blue found",rgb)
		else:
			ties.append(rgb)
		colors.append(rgb)
	web.append(l2)
web.append('</style>')
web.append('<body>')

web.append('<p>REDS</p.>')
start = '<div class="'
two = '">class: '
three = ' rgb('
comma = ','
end = ')</div>'
for c in reds:
	l = f"{start}{c[3]}{two}{c[3]}{three}{c[0]}{comma}{c[1]}{comma}{c[2]}{end}"
	web.append(l)
web.append('<p>GREENS</p.>')
for c in greens:
	l = f"{start}{c[3]}{two}{c[3]}{three}{c[0]}{comma}{c[1]}{comma}{c[2]}{end}"
	web.append(l)
web.append('<p>BLUES</p.>')
for c in blues:
	l = f"{start}{c[3]}{two}{c[3]}{three}{c[0]}{comma}{c[1]}{comma}{c[2]}{end}"
	web.append(l)
web.append('<p>TIES</p.>')
for c in ties:
	l = f"{start}{c[3]}{two}{c[3]}{three}{c[0]}{comma}{c[1]}{comma}{c[2]}{end}"
	web.append(l)
web.append('</body>')
web.append('</html>')

for l in web:
	print(l)
sys.exit()
