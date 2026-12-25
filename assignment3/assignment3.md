github repo link - https://github.com/AdityaBiswas-ctrl/enterprice-integeration-agent

why this is hard -?
ans --
The hard part wasn't getting an agent to act, it was stopping it from doing the wrong thing with tickets, customer records and refunds.
So I split it into a planner, executor and reviewer that can retry when something fails, and ask a human when approval is needed.
On 77 synthetic tickets it resolved 41.6% on its own and 10.4% after refund approval, escalated 48%, and had zero unsafe outcomes.