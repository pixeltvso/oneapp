
frappe.ui.form.on('Service Request', {
  refresh(frm) {
    const steps = ['Visit Done','Picked','Estimation Shared','Approved','Re-estimate','Repair Completed','Delivered'];
    steps.forEach(s => {
      frm.add_custom_button(s, () => {
        frm.set_value('status', s);
        frm.save();
      }, __('Quick Update'));
    });
  }
});
