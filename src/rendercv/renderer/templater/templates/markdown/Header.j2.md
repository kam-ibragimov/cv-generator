{% if cv.name %}
# {{ locale.markdown_header.title|replace("NAME", cv.name) }}
{% endif %}

{% if cv.phone %}
- {{ locale.markdown_header.phone }}: {{cv.phone|replace("tel:", "")|replace("-"," ")}}
{% endif %}
{% if cv.email %}
- {{ locale.markdown_header.email }}: [{{cv.email}}](mailto:{{cv.email}})
{% endif %}
{% if cv.location %}
- {{ locale.markdown_header.location }}: {{cv.location}}
{% endif %}
{% if cv.website %}
- {{ locale.markdown_header.website }}: [{{cv.website|replace("https://","")|replace("/","")}}]({{cv.website}})
{% endif %}
{% if cv.social_networks %}
    {% for network in cv.social_networks %}
- {{network.network}}: [{{network.username}}]({{network.url}})
    {% endfor %}
{% endif %}
