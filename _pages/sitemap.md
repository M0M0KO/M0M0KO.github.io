---
layout: archive
title: "Sitemap"
permalink: /sitemap/
section: sitemap
---

{% include base_path %}

[XML sitemap]({{ base_path }}/sitemap.xml)

<h2>Pages</h2>
{% for post in site.pages %}
  {% if post.url == '/' %}<p><a href="/">About Me</a></p>
{% elsif post.url == '/cn/' %}<p><a href="/cn/">关于我</a></p>
{% elsif post.title and post.sitemap != false %}<p><a href="{{ post.url }}">{{ post.title | escape }}</a></p>{% endif %}
{% endfor %}

{% if site.posts.size > 0 %}
<h2>Posts</h2>
{% for post in site.posts %}
  {% if post.title and post.sitemap != false %}<p><a href="{{ post.url }}">{{ post.title | escape }}</a></p>{% endif %}
{% endfor %}

{% endif %}

{% for collection in site.collections %}
{% unless collection.output == false or collection.label == "posts" or collection.docs.size == 0 %}
  <h2>{{ collection.label }}</h2>
{% endunless %}
{% for post in collection.docs %}
  {% unless collection.output == false or collection.label == "posts" %}
  {% if post.title and post.sitemap != false %}<p><a href="{{ post.url }}">{{ post.title | escape }}</a></p>{% endif %}
  {% endunless %}
{% endfor %}
{% endfor %}
