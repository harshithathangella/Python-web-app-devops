{{- define "python-web-app.name" -}}
python-web-app
{{- end -}}

{{- define "python-web-app.fullname" -}}
{{ include "python-web-app.name" . }}-release
{{- end -}}
