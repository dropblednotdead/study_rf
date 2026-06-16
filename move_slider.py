import os

path_main = r'main\templates\main\main.html'
path_user = r'main\templates\main\user_applications.html'

with open(path_main, 'r', encoding='utf-8') as f:
    main_html = f.read()

slider_start = main_html.find('<section class="section slider-stage">')
if slider_start != -1:
    slider_end_tag = '</section>'
    slider_end = main_html.find(slider_end_tag, slider_start) + len(slider_end_tag)
    slider_html = main_html[slider_start:slider_end]

    main_html = main_html[:slider_start] + main_html[slider_end:]

    with open(path_main, 'w', encoding='utf-8') as f:
        f.write(main_html)

    with open(path_user, 'r', encoding='utf-8') as f:
        user_html = f.read()

    insert_pos = user_html.find('<section class="section cabinet-hero">')
    if insert_pos != -1:
        user_html = user_html[:insert_pos] + slider_html + '\n\n' + user_html[insert_pos:]
        with open(path_user, 'w', encoding='utf-8') as f:
            f.write(user_html)
