import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt


class ExpensePaymentEntry(Document):
    def validate(self):
        self.validate_expense_accounts()
        self.validate_cost_centers()
        self.validate_amounts()
        self.set_missing_cost_centers()
        self.set_bank_account()

    def set_bank_account(self):
        """Set cash or bank account based on mode of payment"""
        if self.mode_of_payment:
            account = frappe.db.get_value(
                "Mode of Payment Account",
                {"parent": self.mode_of_payment, "company": self.company},
                "default_account",
            )
            if not account:
                frappe.throw(
                    _("No default account set for Mode of Payment {0}").format(
                        self.mode_of_payment
                    )
                )
            self.cash_or_bank_account = account

    def validate_expense_accounts(self):
        """Validate expense accounts"""
        for item in self.expenses_details:
            account = frappe.db.get_value(
                "Account", item.account, ["root_type", "company", "is_group"], as_dict=1
            )
            if not account:
                frappe.throw(
                    _("Row #{0}: Account {1} does not exist").format(
                        item.idx, item.account
                    )
                )
            if account.is_group:
                frappe.throw(
                    _("Row #{0}: Account {1} cannot be a group account").format(
                        item.idx, item.account
                    )
                )
            if account.root_type != "Expense":
                frappe.throw(
                    _("Row #{0}: Account {1} must be an Expense account").format(
                        item.idx, item.account
                    )
                )
            if account.company != self.company:
                frappe.throw(
                    _("Row #{0}: Account {1} does not belong to company {2}").format(
                        item.idx, item.account, self.company
                    )
                )

    def validate_cost_centers(self):
        """Validate cost centers"""
        if self.cost_center:
            cc = frappe.db.get_value(
                "Cost Center", self.cost_center, ["company", "is_group"], as_dict=1
            )
            if not cc:
                frappe.throw(_("Default Cost Center is invalid"))
            if cc.company != self.company:
                frappe.throw(
                    _("Default Cost Center does not belong to company {0}").format(
                        self.company
                    )
                )
        for item in self.expenses_details:
            if item.cost_center:
                cc = frappe.db.get_value(
                    "Cost Center", item.cost_center, ["company", "is_group"], as_dict=1
                )
                if not cc:
                    frappe.throw(_("Row #{0}: Cost Center is invalid").format(item.idx))
                if cc.company != self.company:
                    frappe.throw(
                        _(
                            "Row #{0}: Cost Center does not belong to company {1}"
                        ).format(item.idx, self.company)
                    )

    def validate_amounts(self):
        """Validate amounts and check for differences"""
        if not self.total_expense_amount or flt(self.total_expense_amount) <= 0:
            frappe.throw(_("Total Expense Amount must be positive"))
        total_child_amount = sum(
            flt(item.amount) for item in self.expenses_details if item.amount
        )
        if flt(self.total_expense_amount) != total_child_amount:
            difference = flt(self.total_expense_amount) - total_child_amount
            frappe.throw(
                _(
                    "Total amount difference detected!\nTotal Expense Amount: {0}\nSum of Account Amounts: {1}\nDifference: {2}"
                ).format(
                    frappe.format_value(self.total_expense_amount, "Currency"),
                    frappe.format_value(total_child_amount, "Currency"),
                    frappe.format_value(abs(difference), "Currency"),
                )
            )

    def set_missing_cost_centers(self):
        """Set default cost center in items"""
        if self.cost_center:
            for item in self.expenses_details:
                if not item.cost_center:
                    item.cost_center = self.cost_center

    def on_submit(self):
        self.create_journal_entry()

    def create_journal_entry(self):
        """Create Journal Entry on submit"""
        try:
            je = frappe.new_doc("Journal Entry")
            je.posting_date = self.posting_date
            je.company = self.company
            je.custom_expense_payment_entry = self.name
            je.user_remark = self.remarks or _(f"Expense Payment Entry {self.name}")

            je.append(
                "accounts",
                {
                    "account": self.cash_or_bank_account,
                    "credit_in_account_currency": self.total_expense_amount,
                    "cost_center": self.cost_center,
                },
            )

            for item in self.expenses_details:
                je.append(
                    "accounts",
                    {
                        "account": item.account,
                        "debit_in_account_currency": item.amount,
                        "cost_center": item.cost_center,
                        "user_remark": item.remarks,
                    },
                )

            je.insert()
            je.submit()

            je_link = frappe.get_desk_link("Journal Entry", je.name)
            frappe.msgprint(
                _("Journal Entry {0} created successfully").format(je_link),
                indicator="green",
            )
        except Exception as e:
            frappe.db.rollback()
            frappe.log_error("Journal Entry creation failed", str(e))
            frappe.throw(_("Error creating Journal Entry: {0}").format(str(e)))

    def on_cancel(self):
        self.cancel_linked_journal_entries()

    def cancel_linked_journal_entries(self):
        """Cancel linked journal entries"""
        journal_entries = frappe.get_all(
            "Journal Entry",
            filters={"docstatus": 1, "user_remark": ["like", "%{}%".format(self.name)]},
        )
        for je in journal_entries:
            try:
                doc = frappe.get_doc("Journal Entry", je.name)
                doc.cancel()
                je_link = frappe.get_desk_link("Journal Entry", je.name)
                frappe.msgprint(_("Journal Entry {0} cancelled").format(je_link))
            except Exception as e:
                frappe.log_error("Journal Entry cancellation failed", str(e))
                frappe.throw(
                    _("Error cancelling Journal Entry {0}: {1}").format(je.name, str(e))
                )


@frappe.whitelist()
def get_mode_of_payment_account(mode_of_payment, company):
    return frappe.db.get_value(
        "Mode of Payment Account",
        {"parent": mode_of_payment, "company": company},
        "default_account",
    )
