import smtplib

import frappe
from frappe import _
from frappe.email.smtp import SMTPServer

from frappe.email.doctype.email_queue.email_queue import (  # noqa: 501 isort:skip
    EmailQueue,
    SendMailContext,
)


class SMTPRelayServer(SMTPServer):
    @property
    def session(self):
        if self.is_session_active():
            return self._session

        SMTP = smtplib.SMTP_SSL if self.use_ssl else smtplib.SMTP

        try:
            _session = SMTP(self.server, self.port)
            if not _session:
                frappe.msgprint(
                    _("Could not connect to outgoing email server"),
                    raise_exception=frappe.OutgoingEmailError,
                )

            self.secure_session(_session)
            self._session = _session
            return self._session

        except smtplib.SMTPAuthenticationError:
            self.throw_invalid_credentials_exception()

        except OSError:
            # Invalid mail server -- due to refusing connection
            frappe.throw(
                _("Invalid Outgoing Mail Server or Port"),
                title=_("Incorrect Configuration"),
            )


def email_send(email_queue: EmailQueue, sender, recipient, message):
    email_account = email_queue.get_email_account()
    smtp_server_instance = SMTPServer
    if email_account.custom_is_smtp_relay:
        smtp_server_instance = SMTPRelayServer

    with SendMailContext(
        email_queue,
        smtp_server_instance=smtp_server_instance,
    ) as ctx:
        if not frappe.flags.in_test:
            ctx.smtp_server.session.sendmail(
                from_addr=sender,
                to_addrs=recipient.recipient,
                msg=message,
            )
        try:
            ctx.add_to_sent_list(recipient)
        except AttributeError:
            pass
