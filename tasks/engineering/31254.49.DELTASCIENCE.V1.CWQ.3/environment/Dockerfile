FROM registry.dp.tech/public/pkscience-cwq-3-agent@sha256:a1ef3b4cd70b4034f9df965d3f508c520f7aadd1f914b48d469771c11f40805b
RUN rm -f /root/.gitconfig /root/.curlrc /root/.wgetrc /root/.condarc /root/.pip/pip.conf \
    /root/.lbg_machine_cmd.sh /root/.bash_history /speedUp.sh /start.log /exec_time.txt \
    /tmp/sshd-* /run/sshd.pid /run/supervisord.log /var/log/supervisor/supervisord.log \
    && (passwd -l root >/dev/null 2>&1 || true)
