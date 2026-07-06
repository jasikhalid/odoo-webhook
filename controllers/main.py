# -*- coding: utf-8 -*-
import json
from odoo import http
from odoo.http import request
class WebhookController(http.Controller):
    @http.route('/web/hook/139aa2b7-467c-4c01-a472-e6837d4a70d8', type='http', auth='public')
    def handle_web_form_submission(self, **post):
        print("###############################################################3")

        name = post.get('name')
        email = post.get('email')
        phone = post.get('phone')

        request.env['res.partner'].sudo().create({
            'name': name,
            'email': email,
            'phone': phone,
        })