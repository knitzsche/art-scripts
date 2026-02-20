#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
fname = sys.argv[1]
lines = open(fname).readlines()
web = []
web.append('<html>')
web.append('<head>')
web.append('<style>')



styles = []
for l in lines:
	l2 = ''
	if not l.startswith('/'):
		l2 = l.replace('.',".c")
		l2 = l2.replace('color','background-color')
		l2 = l2.rstrip()
		style = l2.split()[0]
		styles.append(style[1:])
	web.append(l2)
web.append('</style>')
web.append('<body>')


for s in styles:
	l = '<div class="'+s+'">class: '+s+'</div>'
	web.append(l)
web.append('</body>')
web.append('</html>')

for l in web:
	print(l)
sys.exit()
