/** @odoo-module **/

import { registry } from "@web/core/registry";

// Change this string on each release.
const DIGITZ_VERSION = "Digitz v1.0.3";

registry.category("user_menuitems").add(
    "digitz_version",
    () => ({
        type: "item",
        id: "digitz_version",
        description: DIGITZ_VERSION,
        callback: () => {},
        sequence: 0,
    }),
    { force: true }
);
