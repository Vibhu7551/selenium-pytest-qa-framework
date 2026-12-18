# Manual Test Cases — SauceDemo
| ID | Module | Scenario | Steps | Expected | Priority |
|---|---|---|---|---|---|
| TC01 | Login | Valid login | Enter standard_user/secret_sauce, click Login | Products page, 6 items | High |
| TC02 | Login | Wrong username | wrong_user + valid password | Error: do not match | High |
| TC03 | Login | Wrong password | Valid user + wrong password | Error: do not match | High |
| TC04 | Login | Empty fields | Click Login empty | Username is required | Medium |
| TC05 | Login | Empty password | User only, click Login | Password is required | Medium |
| TC06 | Login | Locked user | locked_out_user login | Locked out error | High |
| TC07 | Cart | Add 1 item | Add backpack | Cart badge = 1 | High |
| TC08 | Cart | Add 2 items | Add backpack + bike light | Cart badge = 2 | Medium |
| TC09 | Cart | Remove item | Add, open cart, remove | Cart empty | High |
| TC10 | Checkout | Complete order | Cart > Checkout > fill info > Finish | Thank you message | High |
| TC11 | Checkout | Missing info | Checkout with empty form | First Name is required | Medium |
| TC12 | Inventory | Product count | Login, count items | 6 products displayed | Low |
