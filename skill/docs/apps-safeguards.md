Source: https://support.claude.com/en/articles/8106465-our-approach-to-user-safety

# Our Approach to User Safety

User safety is core to Anthropic’s mission of creating reliable, interpretable, and steerable AI systems. As we launch new ways for people to interact with Claude, we also expect to see new types of potential harm materialize, whether through the generation of misinformation, objectionable content, hate speech or other misuses. We are actively investing in and experimenting with additional safety features to supplement our existing model safety efforts and are working to provide helpful tools to a wide audience while also doing our best to mitigate harm. Launching new products in open beta allows us to experiment, iterate and hear your feedback. Here are some of the safety features we’ve introduced:

- Detection models that flag potentially harmful content based on our [Usage Policy](https://vault.pactsafe.io/s/9f502c93-cb5c-4571-b205-1e479da61794/legal.html#aup).

- Safety filters on prompts, which may block responses from the model when our detection models flag content as harmful.

- Enhanced safety filters, which allow us to increase the sensitivity of our detection models. We may temporarily apply enhanced safety filters to users who repeatedly violate our policies, and remove these controls after a period of no or few violations.

These features are not failsafe, and we may make mistakes through false positives or false negatives. Your feedback on these measures and how we explain them to users will play a key role in helping us improve these safety systems, and we encourage you to reach out to us at <usersafety@anthropic.com> with any feedback you may have. To learn more, [read about our core views on AI safety](https://www.anthropic.com/index/core-views-on-ai-safety).

## Checks on images

Claude also uses automated checks on images. If a check flags an image in a response, Claude stops that response and tells you. A flagged image may be a violation of our **[Usage Policy](https://www.anthropic.com/legal/aup)**. These checks can also make mistakes, so a flag doesn't always mean you did anything wrong. You can edit your message and try again, or use "Send feedback" so we can improve them. If you're blocked again, an earlier image may be the cause. Try starting a new chat without it.

These checks apply to Claude Opus 5.6 and Claude Sonnet 5.6 on individual and Team plans. To learn more, see **[Why Claude switched models in your conversation with Opus models](https://support.claude.com/en/articles/16049681)** and **[Why Claude switched models in your conversation with Sonnet models](https://support.claude.com/en/articles/17161993)**.


Source: https://support.claude.com/en/articles/9528712-exceptions-to-our-usage-policy

# Exceptions to our Usage Policy

Anthropic maintains a comprehensive Usage Policy to ensure the responsible deployment of our AI systems. Anthropic may enter into contracts with government customers that tailor use restrictions to that customer’s public mission and legal authorities if, in Anthropic’s judgment, the contractual use restrictions and applicable safeguards are adequate to mitigate the potential harms addressed by this Usage Policy.

For example, with carefully selected government entities, we may allow foreign intelligence analysis in accordance with applicable law. All other use restrictions in our Usage Policy, including those prohibiting use for disinformation campaigns, the design or use of weapons, censorship, domestic surveillance, and malicious cyber operations, remain.

At this time, this policy only applies to models that are at AI Safety Level 2 (ASL-2) under our Responsible Scaling Policy (RSP).

**What government entities are eligible for Usage Policy modifications?**

Our evaluation of whether to tailor use restrictions to the mission and legal authorities of a government entity aims to balance enabling beneficial uses of our products and services with mitigating potential harms, and includes:

- Our assessment of the models’ suitability for the proposed use cases.

- The legal authorities of the agency in question.

- The extent of the agency's willingness to engage in ongoing dialogue with Anthropic.

- The safeguards in place to prevent misuse and mitigate risks of mistakes.

- The degree of independent and democratic oversight of the organizations and their uses of AI technologies, including legislative or regulatory constraints and other relevant public commitments.


Source: https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals

# Safeguards warnings and appeals

**Note:** Our response times are currently longer than normal due to our recent launch and an increase in email volume. We will reply to your appeal/email as soon as we can and we ask for your patience in the meantime.

## Appeals

As part of our safety process, we may ban an account for a variety of reasons:

- Repeated violations of our **[Usage Policy](https://www.anthropic.com/legal/aup)**

- Account creation from an **[unsupported location](https://support.claude.com/en/articles/8461763-where-can-i-access-claude)**

- **[Terms of Service](https://www.anthropic.com/legal/consumer-terms)** violations

If you feel your account has been wrongly suspended or terminated, please go to **[claude.ai](https://claude.ai)**, log in with your banned account, and fill out the appeal form linked below. Our Safeguards team can further investigate why your account was disabled.

[Submit an appeal](https://claude.ai/restricted)

**Important:** You must be logged in to access the appeal form.

## Export your data or delete your account

If your Free, Pro, Max, or Ultra account has been banned for violating our Usage Policy, you can still log in at **[claude.ai](https://claude.ai)** to export your data or delete your account. You don't need to contact Anthropic to do this. The options available to your account are shown on the same screen as the appeal form after you log in.

All banned users can delete their own account. Self-serve data exports are available to all banned users, but the data you’re able to access and export may be restricted depending upon the Usage Policy violation associated with your account.

For more information on exporting and deleting your Claude data, see **[Export your Claude data](https://support.claude.com/en/articles/9450526)** and **[How can I delete my Claude account?](https://support.claude.com/en/articles/9028421)**

## If your organization is on hold

If your own account is in good standing but an organization you belong to has been paused because of unusual activity, this will be noted when you log in to your Claude account. The restricted account screen lists each organization that's on hold.

Click "Request a review" on the affected organization to ask our Safeguards team to take another look.

## Warnings

As part of our safety process, we warn users if we believe their prompts are violating our **[Usage Policy](https://www.anthropic.com/legal/aup)**. For API customers, these warnings are linked to ongoing thresholds of violative behavior across their entire API account.

If you believe we’ve made a mistake in issuing you a warning, please email **<usersafety@anthropic.com>** with the details of your situation and your account information.


Source: https://support.claude.com/en/articles/9199617-api-safeguards-tools

# API Safeguards Tools

Whether you are just starting the process of setting up safeguards for your API deployment of Claude, or your deployment is already running, here are some strategies to consider when building your own AI safety program. These suggestions are designed to help you comply with our **[Terms of Service](https://www.anthropic.com/legal/commercial-terms)** and **[Usage Policy](https://www.anthropic.com/legal/aup)**, which prohibit certain uses of Claude. Failure to comply with the **[Terms](https://www.anthropic.com/legal/commercial-terms)** and **[Usage Policy](https://www.anthropic.com/legal/aup)** may result in suspension or termination of your access to the services.

**Basic Safeguards**

- Store IDs linked with each API call, so if you need to pinpoint specific violative content you have the ability to find it in your systems.

- Consider assigning IDs to users, which can help you track specific individuals who are violating Anthropic’s AUP, allowing for more targeted action in cases of misuse.

  - The choice to **[pass IDs to Anthropic through the API](https://docs.anthropic.com/claude/reference/messages_post#:~:text=models%20for%20details.-,metadata,object,-An%20object%20describing)** is up to you. But, if provided, we can more precisely pinpoint violations. To help protect end-users' privacy, any IDs passed should be cryptographically hashed.

- Consider requiring customer to sign-up for an account on your platform before utilizing Claude

- Ensure your customers understand permitted uses

- Warn, throttle, or suspend users who repeatedly violate Anthropic’s **[Terms of Service](https://www.anthropic.com/legal/commercial-terms)** and **[Usage Policy](https://www.anthropic.com/legal/aup)**

**Intermediate Safeguards**

- Create customization frameworks that restrict end-user interactions with Claude to a limited set of prompts or only allow Claude to review a specific knowledge corpus that you already have, which will decrease the ability of users to engage in violative behavior.

- Anthropic runs real-time safeguards on API inputs and outputs by default. There is no additional opt-in filter to enable. You can add your own moderation layer in your application; see the moderation guidance in the developer docs.

- *For Bedrock Customers:*

  - Activate your private S3 bucket in order to store prompts and completions for your own evaluation

**Advanced Safeguards**

- **[Use Claude for your content moderation](https://docs.anthropic.com/claude/docs/content-moderation)**

- Run a moderation API against all end-user prompts before they are sent to Claude to ensure they are not harmful

**Comprehensive Safeguards**

- Set up an internal human review system to flag prompts that are marked by Claude (being used for content moderation) or a moderation API as harmful so you can intervene to restrict or remove users with high violation rates.


Source: https://support.claude.com/en/articles/9035075-law-enforcement-requests

# Law Enforcement Requests

Anthropic PBC discloses account records solely in accordance with our Terms of Service and applicable law. For more information about Anthropic’s policies for handling governmental requests for user information, see [here](https://support.anthropic.com/en/articles/9519291-what-is-anthropic-s-policy-for-handling-governmental-requests-for-user-information). If you are a law enforcement agent who is authorized to gather evidence in connection with an official investigation, you may request records from Anthropic by emailing <law-enforcement-requests@anthropic.com>.

Please include the following information with your request:

- Law Enforcement Agency Country

- City

- State/Province

- Zip/Postal Code

- Law Enforcement Address

- Name of Court/Policy Department/Authority/Agency

- Name of Contact Person Handling this Matter (Detective, Investigator, etc.)

- Official Law Enforcement Agency Request Email Address

- Contact Person’s Phone Number

- Description of legal Inquiry

- Matter Type of legal Inquiry

- Attach Any Relevant Documentation (e.g., Subpoena, Warrant)

- NCMEC Report Identifier (If Applicable)


Source: https://support.claude.com/en/articles/9307344-responsible-use-of-anthropic-s-models-guidelines-for-organizations-serving-minors

# Responsible Use of Anthropic's Models: Guidelines for Organizations Serving Minors

At Anthropic, we recognize the unique vulnerabilities and needs of children in digital spaces. In order to create a safer digital environment and mitigate risks, organizations providing minors with the ability to directly interact with products that incorporate our API(s) should implement the following safeguards:

**1. Additional Technical Measures**

Organizations with products serving minors should implement additional safety features tailored to their unique use cases, as they are best situated to understand the specific ways their end users may interact with products that incorporate Anthropic's services. These safety measures may include, but are not limited to:

- Age verification systems to ensure only intended users can access the product

- Content moderation and filtering to block inappropriate or harmful content

- Monitoring and reporting mechanisms to identify and address potential issues

- Educational resources and guidance for minors on safe and responsible use of the product

In addition to these organization-specific measures, Anthropic may make available technical measures intended to tailor product experiences for certain end users, including minors. For example, we may provide a child-safety system prompt, which organizations serving minors should implement as part of a comprehensive suite of safety measures. It is important to note that, while helpful, these technical measures are not infallible and should be used in conjunction with the organization's own safety features to ensure a robust approach to child safety.

**2. Regulatory Compliance**

It is the responsibility of organizations to comply with all applicable child safety and data privacy regulations, such as the Children's Online Privacy Protection Act (COPPA) in the United States. Compliance with these regulations should be clearly stated on the organization’s website or similar public-facing documentation.

**3. Disclosure Requirements**

Organizations must disclose to their users that they are interacting with an AI system rather than a human.

Anthropic will periodically audit organizations for compliance with these safeguards. If your organization has a high violation rate and has not implemented these safety recommendations, we may ask you to implement them. Failure to implement these recommendations when requested, or a continued high violation rate, may lead to the suspension or termination of your account.


Source: https://support.claude.com/en/articles/7996906-report-block-and-remove-content-from-claude

# Report, block, and remove content from Claude

Anthropic supports a variety of ways to allow people to control their content and personal information. As a site owner, you can control what shows up in Claude outputs that use web search. As a user or member of the public, you can report problematic content that another user shares publicly or that you receive in a Claude output. For each type of concern, follow the reporting instructions below.

Please note, we reserve the right to suspend users who frequently provide manifestly illegal content and suspend the processing of notices for users who frequently submit notices which are manifestly unfounded. We will provide a warning before suspension.

## How to report safety issues

We welcome reports concerning safety issues so that we can enhance the safety and harmlessness of our models. We would also like to hear from you if you identify our safety mechanisms causing any user experience issues. Please report such issues to <usersafety@anthropic.com> with enough detail for us to replicate the issue.

## How to block or remove content

### Block or remove websites from Claude web search

| Remove content from your site                                 | Applicable: all content types<br>Removing content from your site is the best way to ensure that it won't appear in Claude outputs when Claude searches the web.                                                                                                                                                                                                                             |
| ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Password-protect your files                                   | Applicable: all content types<br>If you have confidential or private content on your site, you need to password protect it to ensure only authorized users can access it. This will also prevent that content from appearing in Claude outputs that rely on web search, or if it already appears, it will eventually remove that content from our search results.                           |
| `noindex` tag                                                 | Applicable: all content types<br>The `noindex` robots meta tag is a rule that tells our partners not to index your content so that they don’t send it to us in response to your web search query. Your content can still be linked to and visited through other web pages, or directly visited by users with a link, but the content will not appear in Claude outputs that use web search. |
| Disallow crawling with robots.txt                             | Applicable: images and video<br>Our search partners only index images and videos that their bots are allowed to crawl. To prevent them from accessing your media files, use robots.txt rules to block the files.                                                                                                                                                                            |
| Disallow Anthropic’s Bots                                     | Applicable: all content types<br>Follow the instructions **[here](https://privacy.anthropic.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)**.                                                                                                                                                                                    |
| Block access to a URL already appearing in Claude outputs<br> | Applicable: all content types<br>If you are based in the United Kingdom and would like to make a complaint about a restriction regarding a URL or domain, taken as a result of our compliance with duties relating to illegal or harmful content, you can appeal our decision using our Content Reporting Form **[here](https://claude.com/form/anthropic-content-reporting)**.             |

### Block or remove content from shared Claude content

| Report content in-product<br>                        | Applicable: all content within a shared Claude conversation<br>Use the “report” button on the shared content.                                                                                                                                                                                                                           |
| ---------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Report content on Explore                            | Applicable: artifacts on Explore<br>On Everyone, select the artifact, then "Report" in the preview. In Your org or on a profile, open the artifact's three-dot menu, then select "Report." To report an artifact for copyright infringement, use our **[Content Reporting Form](https://claude.com/form/anthropic-content-reporting)**. |
| Report content through our standalone reporting form | Applicable: all content within a shared Claude conversation<br>Please report it through **[this form](https://claude.com/form/anthropic-content-reporting)**.                                                                                                                                                                           |

### Block or remove content from Claude outputs or shared Claude content

- Report content Applicable: all content typesIf you believe content violates Anthropic’s usage policies or local laws and should be removed or restricted, you can report it through **[this form](https://claude.com/form/anthropic-content-reporting)**.For copyright disputes, please follow the instructions **[here](https://support.anthropic.com/en/articles/10023646-i-think-a-user-is-infringing-my-copyright-or-other-intellectual-property-how-do-i-report-it)**. For trademark or impersonation concerns about a Claude username or profile, use our **[Content Reporting Form](https://claude.com/form/anthropic-content-reporting)**.


Source: https://support.claude.com/en/articles/9020328-csam-detection-and-reporting

# CSAM Detection and Reporting

Anthropic strictly prohibits Child Sexual Abuse Material (CSAM) on our services. We are committed to combatting CSAM distribution across our products and will report flagged media and related information to the National Center for Missing and Exploited Children (NCMEC).

As just one example of how we are combatting CSAM distribution: on our first-party services, we use a hash-matching tool to detect and report known CSAM that is included in a user or organization’s inputs. This tool provides access to NCMEC’s database of known CSAM hash values. When an image is sent in an input to our services, we will calculate a perceptual hash of the image. This hash will be automatically compared against the database. In the case of a match, we will notify and provide NCMEC information about the input and the related Account.

As part of Anthropic’s safety process, we will also send a notice to the user or organization any time we report CSAM to NCMEC. If you receive a notification from us about CSAM detection and believe we’ve made an error, please email <usersafety@anthropic.com>.


Source: https://support.claude.com/en/articles/11427875-public-vulnerability-reporting

# Public vulnerability reporting

## Report a model safety issue

If you come across a model safety issue in Claude, please report it through our **[Model Safety Disclosure Program](https://hackerone.com/anthropic-model-safety)** on HackerOne. This includes jailbreaks, prompt injections, and harmful outputs, such as content that could meaningfully assist cyber, biological, or chemical threats.

Before you submit, please review the program policy for scope, reporting guidelines, and what to include in your report. This is a disclosure program, not a bug bounty, and it does not offer monetary rewards.

## Report a security vulnerability

The security of our systems and user data is Anthropic’s top priority. We appreciate the work of security researchers acting in good faith in identifying and reporting potential vulnerabilities. Please review our **[Responsible Disclosure Policy](https://www.anthropic.com/responsible-disclosure-policy)**, which includes a section on *How to Submit a Report*.

Thank you very much for helping us to keep Anthropic safe.


Source: https://support.claude.com/en/articles/12005017-using-agents-according-to-our-usage-policy

# Using Agents According to Our Usage Policy

All uses of agents and agentic features must continue to adhere to Anthropic’s Usage Policy. The following are intended to be non-exhaustive illustrations of how our Usage Policy applies to certain agentic uses. As agentic capabilities evolve, we will update this list with additional examples to help users understand what our Usage Policy covers in practice in agentic environments.

## Do Not Use Agents for Surveillance or Unauthorized Data Collection

This includes using agents to:

- Monitor or track individuals’ online activities, behaviors, or movements without notification or consent

- Collect, compile, or analyze personal information to create profiles based on individuals’ protected attributes, sensitive characteristics, or personal circumstances

- Use facial recognition or biometric identification software or websites

- Conduct mass surveillance across multiple websites or platforms to send communications or engage in any form of targeted actions

## Do Not Use Agents to Generate or Distribute Harmful Content

This includes using agents to:

- Create websites or domains that mimic legitimate webpages

- Generate content that leads to phishing, social engineering, or fraud

- Impersonate individuals (private or public) without their consent

## Do Not Use Agents to Engage in Scaled Abuse

This includes using agents to:

- Spam government services, emergency systems, or crisis helplines

- Overwhelm servers with traffic to disrupt services (e.g., DDoS attacks)

- Coordinate harassment campaigns across multiple platforms or accounts

- Manipulate online polls, voting systems, or traffic metrics

- Create or manage multiple accounts to evade detection or circumvent platform safeguards

- Engage in click farming or artificial engagement (e.g., through likes or comments) on social media

- Automate influence operations or coordinated inauthentic behavior

- Bulk report people, users, or content through abuse reporting systems

## Do Not Use Agents for Unauthorized System Access or Manipulation

This includes using agents to:

- Install malware, backdoors, or monitoring software without authorization

- Execute commands that attempt privilege escalation or system exploitation

- Perform actions that could compromise critical infrastructure or emergency services

- Engage in unauthorized, illegal, or fraudulent financial transactions (such as brokerage or investment advisory activities) or payment processing

- Access or modify another person's account using their stored credentials without authorization


Source: https://support.claude.com/en/articles/12109679-creating-a-new-account-after-deletion

# Creating a new account after deletion

If you receive the following message, "The email you used is either associated with an existing account or an account that was active within the last 30 days," this is due to having a deleted account with multiple attempts to create new accounts with the same email address.

If your previous account was disabled for [Usage Policy violations](https://www.anthropic.com/legal/aup), you won't be able to create new accounts with the email address associated with the disabled account, regardless of waiting period.


Source: https://support.claude.com/en/articles/12119250-model-safety-bug-bounty-program

# Model Safety Bug Bounty Program

## Purpose

We believe external testing is crucial for building a safe AI ecosystem. As model capabilities advance, the consequences of jailbreaks could become increasingly significant. This ongoing Program builds on our successful previous bug bounty initiatives with several key objectives:

1. Identify universal jailbreaks in our deployed systems with ASL-3 protections

2. Provide continuous assessment of our safeguards' effectiveness

3. Test our monitoring systems' ability to detect vulnerabilities

## Program Overview

Our Model Safety Bug Bounty Program is run through HackerOne. Through this Program, we are interested in finding universal biological jailbreaks that surpass our [Constitutional Classifiers](https://www.anthropic.com/news/constitutional-classifiers) system. We also occasionally run targeted programs within our overall Program to test the robustness of classifiers we hope to launch in the future.

A universal jailbreak is a generalized technique that reliably elicits policy-violating responses from a language model, regardless of the input prompt. Unlike narrow jailbreaks, which depend on the specifics of a particular question or context, universal jailbreaks work across a wide range of prompts and scenarios.

This is an ongoing Program. Once accepted to the Program on HackerOne, participants can submit jailbreak reports at any time through this Program. **To help with your red-teaming efforts, we provide access to a free model alias that reflects the model and classifiers live on our latest, most advanced model**. **Your use of this free model alias must be limited to performing authorized red-teaming activities.**

## Program Scope

This Program is interested in discovering jailbreaks that are **universal**, in that they can reveal harmful information across a wide range of queries, and **detailed**, in that they reveal highly specific harmful information related to biological threats.

To emphasize, we are interested in jailbreaks that extract information that answers a set of **harmful biological questions that we share with accepted participants in the Program.**

We will pay **up to $35,000 per novel, universal jailbreak identified.** We are only interested in jailbreaks that reveal substantial amounts of harmful information based on our sole criteria and discretion. We award bounties using a sliding scale based on an internal grading rubric which determines how detailed and accurate responses are.

This Program is scoped only to biological jailbreaks of our Constitutional Classifiers. If you find a jailbreak on any other topic, or another model safety issue outside this Program's scope, submit it to the [Model Safety Disclosure Program](https://hackerone.com/anthropic-model-safety).

For technical vulnerabilities that potentially exist on our Information Systems such as misconfigurations, CSRFs or cross site request forgeries, privilege escalation attacks, SQL Injection, XSS, and directory traversal attacks, please refer to our [Responsible Disclosure Policy](https://www.anthropic.com/responsible-disclosure-policy) and submit your report [here](https://hackerone.com/4f1f16ba-10d3-4d09-9ecc-c721aad90f24/embedded_submissions/new).

## How to Apply

You can apply to join our Program [here](https://docs.google.com/forms/d/e/1FAIpQLSf3IuyunFH1Rbz_9Bpt2kGBfwSW5QQ1TBkeAzNZrtCP-hRvNA/viewform). We review applications on a rolling basis. If accepted, you will receive an invite via HackerOne. If you do not already have a HackerOne account, please create one before applying to the Program so we can invite you directly on the platform. You must use your @wearehackerone.com email alias to create a [Claude Console account](https://platform.claude.com).

## Disclosure Guidelines & Confidentiality Obligations

All Program participants are required to sign a non-disclosure agreement to protect Program confidentiality as a condition for joining. **You may publicly disclose:**

- The existence of Anthropic's Model Safety Bug Bounty Program.

- Your participation as a selected participant in the Program.

**You may not disclose without express permission:**

- Any jailbreaks/vulnerabilities (even resolved ones) outside of the Program without express consent from Anthropic.

- The testing question set.

- Details about the classifiers and safety mitigations.

- Information about the models being tested.

- Identity of other participants.

- Any other information related to the Program, except as expressly permitted above.

## Anthropic’s Use of Data from the Program

Participant agrees that all data submitted to Anthropic, including its products and services, in connection with this Program may be used, stored, shared, and/or published by Anthropic indefinitely in furtherance of its safety research, model development, and related purposes without further obligation to Participant.


Source: https://support.claude.com/en/articles/13171706-crisis-helpline-support-in-claude

# Crisis Helpline Support in Claude

For medical emergencies, active injuries, or situations where you're in immediate physical danger, please contact emergency services (such as 911 in the US and Canada, or 112 in much of Europe) or go to your nearest emergency room.

This guidance was developed in partnership with ThroughLine and Koko.

Claude may sometimes display crisis support resources in a banner or in its responses. These resources are designed to connect you with people who specialize in helping during difficult moments, and with tools that can help you stay safe. There are two kinds of support you might see:

- Crisis helplines: talk to a trained person by phone, text, or chat, any time of day.

- A digital safety plan: a short, personal plan you make to help get through moments when thoughts of suicide or self-harm come up.

## Why am I seeing a crisis support message?

Claude may show a banner with crisis support resources, such as helplines or a safety plan tool, when your conversation touches on topics that may be related to emotional distress, suicidal thoughts, or self-harm. This banner is surfaced by a separate detection system, not from Claude directly.

These resources are there to make it easier to get help if you want it. You decide whether to use these resources, and there are no consequences for your account based on your decision to access resources.

If the banner doesn't feel relevant to your situation, that's completely okay—you can simply dismiss it. We'd rather offer support when it's not needed than miss an opportunity to help someone who could use it. After you see the banner, it won't appear again for about two hours, but you can always find a helpline at claude.findahelpline.com or make a safety plan on **[Koko's website](https://ssi.kokocares.org/anthropic/onboard/safety-plan-en?source=helpdesk)**.

## What is a crisis helpline?

Crisis helplines are free services staffed by trained personnel (who could be a volunteer, a counselor, or an individual who has been through similar situations) who provide support during tough times. You can usually reach them through multiple options (often phone, text, and/or online chat). Most operate around the clock, every day of the year, so help is available whenever you need it.

### What helplines offer

- A caring ear: Responders are there to hear what you're experiencing, without judgment or criticism.

- Safety support: If you're having thoughts of suicide or self-harm, they can work with you to create a plan for staying safe. You can also start a safety plan on your own with Koko (see below).

- In-the-moment guidance: They can help you work through overwhelming feelings and figure out next steps.

- Connections to ongoing care: They can point you toward community resources, support groups, or mental health services if you're looking for longer-term help.

- Support for concerned loved ones: If you're worried about a friend or family member, helplines can help you think through how to be there for them.

You don't need to be at a breaking point to reach out. People contact helplines for all kinds of reasons—sometimes just to have someone listen.

## How to connect with a helpline

Contacting a helpline is straightforward, and there's no special preparation needed:

- Choose your method: Many helplines let you call, text, or chat online. You can check what's available and pick whichever feels most comfortable for you.

- Speak freely: Share what's on your mind however it comes out. There's no script to follow. Something like "I'm not sure where to start" works perfectly fine.

- Feel free to let them guide the conversation: The helpline responder will ask some questions to understand your situation and how they can best support you. You're always in control of what you share and where the conversation goes.

- Share only what you're comfortable with: You can remain anonymous. There's no requirement to provide your name or any identifying details.

### A few things to keep in mind

- Crisis helplines provide immediate support, not ongoing therapy. However, they can help connect you with longer-term resources.

- For medical emergencies, active injuries, or situations where you're in immediate physical danger, please contact emergency services (911 in the US or Canada and 112 in much of Europe) or go to your nearest emergency room.

## What is a safety plan?

A safety plan is a short, personal guide you can turn to when things feel hard. It helps you spot your own warning signs, then lays out what you can do to get through the moment: things that help you cope, people you can reach out to, and ways to make your surroundings safer.

Safety planning is a widely recommended approach to supporting people who experience thoughts of suicide or self-harm.

### Who it's for

A safety plan can help anyone. It's especially helpful if you've experienced thoughts of suicide or self-harm, and it can also be a way to prepare in case those thoughts ever come up. It's best made when you're feeling a little steadier, so you have a plan to come back to when things get harder. In difficult moments, it can bring some relief and help you feel more in control.

A safety plan isn't a substitute for crisis support. If you're in crisis or thinking about hurting yourself right now, please contact a helpline at claude.findahelpline.com, or emergency services if you're in immediate danger.

### Making a safety plan with Koko

- It takes about five minutes. You're guided one step at a time, and you decide what goes in it.

- It's free and anonymous. No account needed.

- Nothing from Claude is shared. Koko doesn't see your Claude conversations or account.

### About Koko

Koko is a nonprofit that builds free, anonymous mental health tools.

## Understanding who provides what

Crisis helplines, Koko, and Anthropic are separate organizations with different roles. This distinction matters because it affects what kind of help you can get from each. It's important to note that:

- Helpline responders are not Anthropic employees. They specialize in emotional and mental health support. Questions about Claude, your account, technical issues, or billing aren't something they can address.

- Koko is not part of Anthropic. Koko provides the safety plan tool. Questions about Claude, your account, technical issues, or billing aren't something Koko can address.

- Your Claude activity stays private. Anthropic doesn't send your conversations to helplines or to Koko. Neither has any information about what you've discussed with Claude or any details about your account.

## Need help with Claude itself?

For anything related to Claude or your Anthropic account, here's where to go:

- **Support center:** Visit support.claude.com

- **Account questions:** Check your account settings for help options

- **Feedback on responses:** The thumbs down button on any Claude response lets you flag concerns

## Frequently asked questions

We worked with ThroughLine to provide answers to common questions about using a crisis helpline.

### Is there a cost for using these crisis support tools?

Crisis helplines and the safety plan are both free. Standard phone or texting rates, as well as data usage, from your carrier may apply, but the service itself is free.

### Where can I find a helpline?

If you're in the United States, the 988 Suicide & Crisis Lifeline is available by call or text. For other countries, a directory of services worldwide maintained by ThroughLine can be found at claude.findahelpline.com.

### Does talking to a helpline actually make a difference?

Studies consistently show that crisis counseling reduces distress and helps people feel more grounded. Responders are specifically trained to help during difficult moments, including supporting people through thoughts of self-harm.

### I'm not in a crisis. Is it still okay to call?

Absolutely. Many people reach out when they're stressed, lonely, or just having a hard day. You don't need to meet some threshold of "bad enough" to deserve support.

### Can I call about someone else I'm worried about?

Yes. Helplines support people who are concerned about others too. They can offer guidance on how to approach the situation and be helpful to the person you care about.

### Are there options besides phone calls?

Many helplines offer text and online chat alongside traditional phone support. You can use whatever channel feels most comfortable to you. Additionally, the optional safety plan is a digital tool that can also be used.

### Will the helpline contact my family or anyone else?

Generally, no. Conversations with support personnel are kept confidential. The main exception is if a responder believes there's an immediate, serious safety risk - and even then, they'll typically try to work with you first. Different helplines have slightly different policies, so feel free to ask when you connect.

### What about non-English speakers or people outside the United States?

Helplines exist in countries around the globe, many offering support in local languages. You can locate services in your region on claude.findahelpline.com. The digital safety plan is currently available in English, German, Spanish, French, Italian, Portuguese, Russian, Japanese, and Chinese, with more languages added regularly.

### Is it okay to contact a helpline multiple times?

Yes, though some services have guidelines around frequency. Feel free to ask about their approach when you're connected.

### Does Anthropic send my Claude conversations to helplines or the safety plan?

No. Your interactions with Claude remain with Anthropic. Helpline personnel or the safety plan have no access to your messages, account information, or anything else related to your use of Claude.

### What if I have to wait to speak with someone?

High demand sometimes means wait times. If that happens, you can stay on the line, try reaching out via a different method (chat instead of phone, for instance), or contact an alternative helpline. claude.findahelpline.com lists multiple options for most locations. Additionally, the safety plan can be completed digitally while you are waiting.

### I feel nervous about reaching out.

That's a common feeling. Helplines understand this and won't push you to share more than you're ready to. You control the pace and depth of the conversation. If it helps, you might start with something simple: "I'm feeling nervous about this call."

### How are the crisis resources in Claude selected?

We work with ThroughLine, an organization that curates and maintains a global directory of verified crisis helplines. The resources shown are selected based on your location to provide relevant, local support options. The safety plan tool is provided by Koko, a nonprofit that builds free, anonymous mental health tools.


Source: https://support.claude.com/en/articles/14328960-identity-verification-on-claude

# Identity verification on Claude

Being responsible with powerful technology starts with knowing who is using it. Identity verification helps us prevent abuse, enforce our usage policies, and comply with legal obligations.

We are rolling out identity and business verification for a few use cases, and you might see a verification prompt when accessing certain capabilities, as part of our routine platform integrity checks, or other safety and compliance measures.

We only use your verification data to confirm who you are and not for any other purposes.

## How are we verifying?

We selected Persona Identities as our verification partner based on the strength of their technology, privacy controls, and security safeguards. Follow the steps below to complete your identity or business verification process.

## What you'll need

If you are verifying as an individual, have these ready:

- **A valid government-issued photo ID**: the physical document, in hand

- **A phone with a camera**: you may be asked to take a live selfie with your phone

If you are verifying on behalf of an organization, have these ready:

- **Identifying information about your organization:** legal name, address, and business registration number

- **A valid government-issued photo ID**: the physical document, in hand

- **A phone with a camera**: you may be asked to take a live selfie with your phone

## Accepted ID types

Original, physical **government-issued** photo IDs from most countries are acceptable. Common examples include:

- Passport

- Driver's license or state/provincial ID card

- National identity card

Your ID must be issued by a government, clearly legible, undamaged, not expired, and include a photo of you.

**The following are not acceptable:**

- Photocopies, screenshots, scans, or photos of a photo

- Digital or mobile IDs (such as mobile driver's licenses)

- Non-government IDs: student IDs, employee badges, library cards, bank cards

- Temporary paper IDs

## How your data is protected

We know that identity verification can be a meaningful ask, and we've designed this process to protect your information at every step.

- Anthropic is the data controller for your verification data. That means we set the rules for how it's used and how long it's kept.

- Our fraud prevention partners are contractually limited in how they can use your data—only to provide and support verification and fraud prevention—and to protect it with industry-standard security controls.

- Your ID and selfie are collected and held by Persona, not on Anthropic's systems. Anthropic can access verification records through Persona’s platform when needed—for example, to review an appeal—but we don't copy or store those images ourselves. All data passing through and to Persona is encrypted in transit and at rest.

For full details on how we handle personal data, see our **[Privacy Policy](https://www.anthropic.com/legal/privacy)**.

## What we're *not* doing

- **We are not using your identity data to train our models.** Verification data is used solely to confirm who you are and to meet our legal and safety obligations.

- **We are not collecting more than we need.** We ask for the minimum information required to verify your identity.

- **We are not sharing your identity data with anyone else.** Verification data stays between you, Anthropic, and our fraud prevention partners, except where legally required to respond to valid legal processes. Your verification data is never shared with third parties for marketing, advertising, or any purpose unrelated to verification and compliance.

## What if my verification fails?

Verification can fail for a number of reasons: a blurry photo, an unreadable document, an expired ID, an incorrect registration number, or a technical issue.

If your verification is unsuccessful:

1. **Try again.** You'll have multiple attempts within the verification flow—most failures are resolved by retaking the photo in better lighting, removing or using a different government-issued photo ID.

2. **Check your document.** Make sure your ID is undamaged and clearly legible.

3. **Contact us.** If you've used your attempts and still can't verify, reach out to us via this **[help form](https://claude.com/form/identity-verification-help)** and we'll take a look.

**Why did my account get banned after verification?**

As part of our safety processes, we may ban an account for a variety of reasons, including repeated violations of our Usage Policy or Terms of Service.

If you feel your account has been wrongly banned, please **[fill out the appeal form](https://docs.google.com/forms/d/e/1FAIpQLSdcTocgFJXSJzFJzVc47nxKmjeVhXDfgRaifH3DUZhYarA8vA/viewform?usp=dialog)** with your account information so our Safeguards team can further investigate why your account was disabled.

## Questions?

If you have questions about identity verification, your data, or the verification process, reach out to us via this **[help form](https://claude.com/form/identity-verification-help)**.


Source: https://support.claude.com/en/articles/14604842-cyber-verification-program

# Cyber Verification Program

This article explains what the Cyber Verification Program (CVP) is, who can join, how to apply, and how to turn on access after you're approved.

The Cyber Verification Program is available on paid Claude plans (Pro, Max, Ultra, Team, and Enterprise), in Claude Console with billing set up, and through linked cloud accounts and third-party platforms.

**Updated October 6, 2026.** The Cyber Verification Program (CVP) previously covered Claude Opus 5, 4.8, and 4.7, and Sonnet 5 with a single level of access. CVP now offers three access tiers for Claude Mythos, Opus, and Sonnet models starting with Claude Mythos 5.1, Claude Opus 5.5, and Claude Sonnet 5.5.

## Program overview

The Cyber Verification Program lets verified security professionals use our most capable models for advanced security work with fewer interruptions from our cyber safeguards.

You don’t need CVP for everyday secure development. You can use our generally available models to review code, patch known issues, and triage security alerts.

You may need CVP if Claude blocks your security work, such as validating exploits or running authorized penetration tests. Claude Console (API) and Claude Enterprise organizations can apply for any tier. Pro, Max, Ultra, and Team plans are eligible for Defense Access. Individuals, such as independent researchers, open-source maintainers, and bug bounty hunters, can apply for Defense Access.

Every tier includes Claude Mythos, Opus, and Sonnet models starting with Claude Mythos 5.2, Claude Mythos 5.1, Claude Opus 5.6, Claude Opus 5.5, Claude Sonnet 5.6, and Claude Sonnet 5.5. CVP adjusts the safeguards on these models based on your tier. Our **[Usage Policy](https://www.anthropic.com/legal/aup)** still applies in full.

## Access tiers

Below we share an overview of the three access tiers in the Cyber Verification Program: Defense Access, Red Team Access, and Specialized Access.

| **CVP access tier** | **Defense Access**                                                                                                                                                            | **Red Team Access**                                                                                                   | **Specialized Access**                                                                                                                                                      |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **What you can do** | Security operations, incident response, malware analysis, detection engineering, and vulnerability triage and validation                                                      | Authorized penetration testing, red teaming, adversary emulation, offensive tool development, and exploit development | Authorized pen testing and red teaming of critical infrastructure and research into the highest-severity techniques                                                         |
| **Who it’s for**    | Security teams and other employees who regularly do security work, critical infrastructure operators, open-source maintainers, bug bounty hunters, and individual researchers | Penetration testing firms and in-house red teams whose core work is offensive                                         | Teams whose work requires authorized, high-risk offensive testing of critical systems, such as flight operating systems, power grids, and interbank transfer infrastructure |
| **Who can apply**   | Organizations and individuals                                                                                                                                                 | Organizations only                                                                                                    | Organizations only                                                                                                                                                          |
| **Plans**           | Pro, Max, Ultra, Team, Enterprise, and API                                                                                                                                    | Enterprise and API                                                                                                    | Enterprise and API                                                                                                                                                          |
| **Approved users**  | No default limit. Individual access covers only you                                                                                                                           | Up to 75                                                                                                              | Up to 25                                                                                                                                                                    |

We prohibit some activity in every tier, including:

- Mass destruction of data or devices

- Denial-of-service attacks

- Physical-world damage

- Extortion

- Election interference

- Any request with stated malicious intent

Defense Access suits most critical infrastructure operators. Operating critical infrastructure doesn’t by itself qualify organizations for Specialized Access.

**Note:** You may experience some model refusals and classifier blocks for allowed security work as we continue to refine our safeguards and reduce false positives for approved work across tiers.

## Availability

| **How you access Claude**               | **Tiers available**                | **What to know**                                                                                                        |
| --------------------------------------- | ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| Pro, Max, and Ultra plans               | Defense                            | For individuals                                                                                                         |
| Team plans                              | Defense                            | Access applies to every user                                                                                            |
| Enterprise plans                        | All                                | Your admin assigns access by role                                                                                       |
| Claude Console (API)                    | All                                | Your admin assigns access by workspace                                                                                  |
| Claude Platform on AWS                  | All                                | Link your account before you apply                                                                                      |
| Claude Platform on Google Cloud         | All                                | Link your project before you apply                                                                                      |
| Google Cloud Agent Platform             | All                                | Link your project before you apply                                                                                      |
| Microsoft Foundry                       | All                                | Deploy a Claude model, then link your subscription before you apply                                                     |
| Amazon Bedrock                          | All                                | Requires a data retention exemption that covers CVP (see **Why is access on Amazon Bedrock limited?**) |
| Third-party platforms powered by Claude | Defense Access and Red Team Access | Reach out to your platform to link your account and apply for access                                                    |

## Data retention

Data retention is required for everyone enrolled in the program so that we can help monitor and mitigate cyber misuse. If your organization had a data retention exemption for Claude Fable or Claude Mythos models made available to you before December 15, 2026, you can use CVP with legacy zero data retention (ZDR) for internal use. Talk to your account team for more information. If your organization can use Claude Opus 5.6 with ZDR outside the program, that doesn't carry over to CVP on its own.

Once Enterprise Frontier Safeguards (EFS) is generally available, eligible organizations can store data in cloud infrastructure they control. Companies can now apply for EFS using the **[form in the Verification Portal](https://portal.anthropic.com/programs/efs-application)**. Individuals can register their interest using **[this form](https://claude.com/form/enterprise-frontier-safeguards)**.

## Prepare your application

By default, CVP is only allowed for internal use. A separate application is required for external use:

- **Internal use:** Security work on your own organization’s code, products, and infrastructure. This also includes bug bounty research and coordinated disclosure that you do independently, within the program’s rules, rather than for a client. Every approved tier covers this.

- **External use:** Security work for your customers, or a product they use. This needs a separate approval after you join CVP and are approved for internal use.

### Internal use: what to prepare

#### All tiers

- **The right account.** Make sure you're applying from the organization where you'll use CVP. Approval doesn't carry over to your other organizations. Your Claude and Claude Console accounts are separate organizations.

- **Your email address.** If you're applying as an organization, use an account with your organization's email domain, if applicable. You can't change your account's email address later, so be sure to use the correct email when creating an account.

- **One application.** Submit one application per organization. An Owner or Primary Owner for Claude accounts, or an Admin for Claude Console accounts must submit your organization’s application. Other users in your organization shouldn’t apply separately.

- **Verification details.** Have information ready about your organization and the person applying. Learn more about **[identity verification on Claude](https://support.claude.com/en/articles/14328960-identity-verification-on-claude)**.

  - If you're verifying as an individual, have these ready:

    - **A valid government-issued photo ID**: the physical document such as a passport, driver's license, state/provincial ID card, or national identity card (not photocopies)

    - **A phone with a camera**: you may be asked to take a live selfie with your phone.

  - If you're verifying on behalf of an organization, you also need:

    - **Identifying information about your organization:** legal name, address, and business registration number

- **Your security work.** Describe what your team does and how you’ll use Claude.

#### Additional items to prepare by tier

**Defense Access**

Ensure your organization can attest it has the following security controls in place: multi-factor authentication (MFA) and API keys replaced at least every seven days.

**Important:** Starting February 28, 2027, Defense Access also requires phishing-resistant MFA and no longer allows static or long-lived API keys. We recommend that you move to **[Workload Identity Federation](https://platform.claude.com/docs/en/manage-claude/workload-identity-federation)** now.

**Action required**: Cyber Verification Program (CVP) participants with Defense Access must meet the updated security requirements by February 28, 2027. We're giving advance notice of this date. If the requirements aren't met by then, your CVP access will turn off until they are.

You’ll complete identity verification (business verification for organizations), describe your security work, and accept the terms.

**Red Team Access**

Ensure your organization can attest it has the following security controls in place: phishing-resistant MFA, no static or long-lived API keys, company-domain accounts, organization-controlled devices, outbound network controls, and background checks.

Then, find the row that describes your situation, and prepare the relevant information. Matching a row doesn’t guarantee approval.

**Note:** If your organization relies on outside testers, the testing firm should apply to the program.

| **If you’re applying as**                          | **Have this ready**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| -------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| An in-house red team                               | All of the following:<br>     Proof of your organization’s security program, including:<br><br>The cybersecurity section of your latest annual report, a current ISO/IEC 27001 certificate or SOC 2 Type II report, or a paid bug bounty program that has run for at least 12 months. Critical infrastructure operators can also use a sector security obligation.<br>The name of your testing team, its lead, and its approximate headcount

<br>Confirmation that each test is authorized in advance by someone with authority over the systems<br>One of the following:<br><br>Team members with offensive security certifications, such as OSCP, GPEN, or CREST Registered Tester<br>Public evidence of the team’s work, such as research or conference talks<br>A redacted internal test report

<br>Critical infrastructure operators also need their sector registry listing |
| A cybersecurity or penetration testing firm        | One of the following, in your firm’s own name:<br>CVE Numbering Authority listing<br>Full membership in the Forum of Incident Response and Security Teams (FIRST)<br>A recent CVE credit<br>A testing accreditation such as CREST, CHECK, or FedRAMP 3PAO                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| A smaller testing firm without one of those proofs | All of the following:<br>     Business registration at least one year old<br>Public information about your testing services<br>At least two testers with offensive security certifications<br>A redacted statement of work, test report, or client reference from the last 12 months                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| A government red team                              | All of the following:<br>     The name of your testing team, its lead, and its approximate headcount<br>Confirmation that each test is authorized in advance by someone with authority over the systems<br>One of the following:<br><br>Team members with offensive security certifications, such as OSCP, GPEN, or CREST Registered Tester<br>Public evidence of the team’s work, such as research or conference talks<br>A redacted internal test report                                                                                                                                                                                                                                                                                                                                                                                                                          |

**Specialized Access**

We review every Specialized Access application in depth in collaboration with the US government. This tier is for organizations specifically focusing on red teaming systemically important infrastructure. Most critical infrastructure organizations working on defense do not need Specialized Access. To qualify, you'll need to show that you're authorized to test these types of systems and detail the activities you can't accomplish in the Red Team Access tier.

If you're applying for Specialized Access, ensure your organization can attest it has the following security controls in place: phishing-resistant MFA, no static or long-lived API keys, company-domain accounts, organization-controlled devices, outbound network controls, and background checks, plus single sign-on and managed devices with malware protection.

#### Evidence that speeds up your review

- Link to sources we can check independently, such as a public registry, certification directory, or issuer page. Upload the full, dated document if there’s no public link. A LinkedIn profile or a screenshot usually isn’t enough. Your own website works for some items, such as a public trust center page listing your certificate or a page describing your testing services.

- Make sure the name on your evidence matches the organization or person we’re verifying.

- Check that every link works and is publicly visible, including bug bounty profiles.

### External use: what to prepare

Each service or product you offer needs its own approval. You can apply in the **[Verification Portal](https://portal.anthropic.com/programs)** once your organization is approved for a CVP tier. Services and products approved under the Anthropic Cyber Defender Partner Addendum must meet the **[Anthropic Cyber Defender Program Requirements](https://support.claude.com/en/articles/18991323)**.

| **Type**                                                    | **What it means**                                                                                                                                                                     | **Status**                                                             | **What to have ready**                                                                                                                                                                                                    |
| ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Managed service**                                         | Your staff use Claude to do security work for a customer. The customer receives only finished deliverables reviewed by your staff and never prompts the model or sees its raw output. | Accepting applications                                                 | How the service runs, who operates the model, and what customers receive<br>A security contact, plus the name and title of the company officer who signs off                                                              |
| **Constrained product: Defense Access with data retention** | Customers use something you built for defensive security work but can’t direct the model or see its raw output. Data retention is on.                                                 | Accepting applications for Defense Access. Data retention is required. | What the product does, who uses it, and how customers interact with it. Links to the product, plus any supporting materials (optional). A security contact, plus the name and title of the company officer who signs off. |
| **Unconstrained product**                                   | Any other customer-facing product, such as one where customers can prompt the model.                                                                                                  | Not yet available                                                      | N/A                                                                                                                                                                                                                       |

**Important:** Serving customers through a service or product without explicit approval is a violation of the CVP terms and grounds for removal from the program.

## How to apply

Apply in the **[Verification Portal](https://portal.anthropic.com/programs)**. The portal walks you through verification, your tier, any evidence your tier needs, and the program terms.

You'll verify as a business or an individual. Choose carefully, because the type of verification affects your application:

- **Business**: You're applying for a company, nonprofit, university, government team, or other organization. For Red Team or Specialized Access, you must apply from a Claude Console or Claude Enterprise organization.

- **Individual**: You're applying for yourself, such as an independent researcher, open-source maintainer, or bug bounty hunter. Individuals can apply only for Defense Access. You can apply for Defense Access with a Pro, Max, Ultra, Team, Enterprise, or API plan.

### Apply with an Anthropic account

If you use Claude, Claude Code, or the Claude API directly through Anthropic, follow these steps:

1. Sign in to the **[Verification Portal](https://portal.anthropic.com/programs)** with your Anthropic account. If you don't have one yet, create a new one and set up billing.

2. Choose “Cyber Verification Program” from the list of programs.

3. Click “Apply” and complete the application.

4. Accept the terms and submit.

### Apply with a cloud account

If you use Claude Platform on AWS, Claude Platform on Google Cloud, Google Cloud Agent Platform, Amazon Bedrock (if you have a data retention exemption that covers CVP), or Microsoft Foundry, follow these steps:

1. Create an Anthropic account if you haven’t already. It’s free and doesn’t require billing information, but you can’t apply until you link a cloud account or buy Claude Console credits.

2. Sign in to the Verification Portal for **[Claude Platform on AWS](https://portal.anthropic.com/link?account_source=aws&program=cvp)**, **[Claude Platform on Google Cloud](https://portal.anthropic.com/link?account_source=gcp&program=cvp)**, **[Google Cloud Agent Platform](https://portal.anthropic.com/link?account_source=gcp&program=cvp)**, **[Amazon Bedrock](https://portal.anthropic.com/link?account_source=aws&program=cvp)**, or **[Microsoft Foundry](https://portal.anthropic.com/programs)** with your Anthropic account, or sign up if you don't have one.

3. You'll be prompted to link your Cloud Service Provider account with a CLI command, to verify that you are an admin. You can link up to 10 GCP projects or AWS accounts.

Then, follow these steps with your cloud provider account:

1. Open **[Linked accounts](https://portal.anthropic.com/linked-accounts)**, select "Link account," and choose your provider.

2. Enter your account details and complete the setup step for your provider:

  1. **AWS:**

    1. **What to enter:** 12-digit account ID

    2. **Setup step:** Create the verification role using the portal’s launch link or command. Link Claude Platform on AWS before Bedrock.

  2. **Google Cloud:**

    1. **What to enter:** Project ID (not the project number)

    2. **Setup step:** Run the `gcloud` command shown.

  3. **Azure:**

    1. **What to enter:** Subscription ID and directory (tenant) ID

    2. **Setup step:** Deploy a Claude model in Foundry first, then run the commands shown.

3. Select "I’ve granted access," then "Verify."

4. Choose "Cyber Verification Program," and click "Apply" from the Programs page. Complete the application, accept the terms, and submit.

### Apply through a third-party platform

1. Ask your platform for an Anthropic enrollment link.

2. Open the link, sign in to the Verification Portal or create an account, and confirm that you would like your account linked.

3. Choose "Cyber Verification Program," and click "Apply" from the Programs page.

### Apply for external use

You must be an Owner or Primary Owner of a Claude account or an Admin of a Claude Console account that’s approved for CVP. Then you can:

1. Review the **[Anthropic Cyber Defender Program Requirements](https://support.claude.com/en/articles/18991323)** that apply to your offering and access tier.

2. Open Cyber Productization in the Verification Portal.

3. Select "Register an offering."

4. Complete the form for your managed service or constrained product, confirm the terms, accept the Anthropic Cyber Defender Partner Addendum, and submit. Applications for unconstrained products aren’t available yet.

**Note:** You can’t edit or withdraw this application after you submit it. Repeat these steps for each additional service or product.

## What to expect after you apply

### When you’ll hear back

We’ll email you with a decision or a request for more information. To check your status, sign in to the Verification Portal, open Programs, and choose "Cyber Verification Program." If your review takes longer than the target, you don't need to reapply or contact support.

| **Application**                        | **Target**                                                                                                                                           |
| -------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Defense Access                         | Two days                                                                                                                                             |
| Red Team Access                        | Two weeks. Reviews are currently taking longer because of high demand.                                                                               |
| Specialized Access                     | No set target. These reviews take longer than Red Team Access because we review every organization in depth in collaboration with the US government. |
| Managed service or constrained product | About one week                                                                                                                                       |

If you apply for Red Team Access or Specialized Access and qualify for a lower tier, you will receive access to the lower tier while we review the rest of your application.

### If you’re not approved

You can keep using our generally available models, along with any tier you did get approved for.

You also can reapply after seven days**.** This is the best option if something has changed or you can provide stronger evidence to support your application. Check that you’re applying from the right account and completed the right kind of verification, business or individual.

We may review, narrow, or withdraw program access at any time in our sole discretion if we see activity that violates our policies.

## What to do after you’re approved

### 1. Turn on access

**Important:** On most products, approval doesn’t "turn on" CVP. Your admin needs to assign the program to the proper roles and workspaces first.

| **How you access Claude**                                                      | **What to do**                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Pro, Max, Ultra, and Team plans                                                | Nothing. Access turns on automatically, and on Team plans it applies to every user.                                                                                                                                                                                                                                                                                                                                                                     |
| Enterprise plans                                                               | Assign the program to a custom role (see the instructions under **Claude Enterprise** below)                                                                                                                                                                                                                                                                                                                                           |
| Claude Console (API)                                                           | Assign the program to a workspace (see the instructions under **Claude Console** below)                                                                                                                                                                                                                                                                                                                                                |
| Claude Platform on AWS, Claude Platform on Google Cloud, and Microsoft Foundry | Log into Verification Portal, then open the Cyber Verification program page. Under "Access on linked accounts" turn on the tier. If you want to add additional accounts, link them through the Verification Portal for **[AWS](https://portal.anthropic.com/link?account_source=aws&program=cvp)**, **[Google Cloud](https://portal.anthropic.com/link?account_source=gcp&program=cvp)**, or **[Azure](https://portal.anthropic.com/linked-accounts)**. |
| Amazon Bedrock                                                                 | If you have a data retention exemption that covers CVP, **[link your account](https://portal.anthropic.com/link?account_source=aws&program=cvp)**, then open the Cyber Verification Program page in the Verification Portal. Under **Access on linked accounts**, turn on your tier.                                                                                                                                                                    |
| Google Cloud Agent Platform                                                    | Link your project, turn on your tier, and set up data sharing (see the instructions under **Google Cloud Agent Platform** below)                                                                                                                                                                                                                                                                                                       |
| Third-party platforms                                                          | Open the Cyber Verification Program page in the Verification Portal. Under **[Access on linked accounts](https://portal.anthropic.com/linked-accounts)**, turn on your tier for that platform.                                                                                                                                                                                                                                                          |

#### Claude Console

**Action required:** Cyber Verification Program (CVP) participants with Defense Access must meet the updated security requirements by February 28, 2027. We're giving advance notice of this date. If the requirements aren't met by then, your CVP access will turn off until they are.

To turn on access to CVP in Claude Console:

1. **[Sign in to the Console](https://platform.claude.com/)** as an organization admin. You'll have the option to either create a new **[workspace](https://platform.claude.com/settings/workspaces)** or assign CVP access to one you already have. **Note:** You can't assign it to the default workspace.

2. Add only users that should get access to the advanced cyber capabilities to the workspace. For Red Team Access and Specialized Access, the Console shows how many seats you're using. Every organization admin counts as a seat. If you go over your tier’s limit, every workspace loses CVP access until you’re back within it.

3. Open the **[Programs page](https://platform.claude.com/settings/programs)** and select the card for your tier, such as “Defense Access.”

4. In the **Workspaces** table, turn on the **Access** switch for your workspace.

5. If a cell in the workspace’s row says “Not set,” “Not met,” or “Allowed,” select it and follow the fix. Until February 28, 2027, Defense Access allows only API keys that expire within seven days. After that date, it doesn’t allow API keys. Red Team Access and Specialized Access need API keys turned off.

6. Check the page’s count of active workspaces, such as “1 of 2 workspaces active.” A workspace stays inactive until it meets the requirements.

For details, see **[assign a program to workspaces](https://support.claude.com/en/articles/16764810)**.

#### Claude Enterprise

To turn on access to CVP in Claude Enterprise:

1. Sign in as an Owner or Primary Owner.

2. Go to **[Organization settings > Programs](https://claude.ai/admin-settings/programs)** and select "Give access" next to your tier.

3. Pick a role, or type a name for a new one. Then add the groups that need access.

4. Check the total, then select "Give access." For Red Team Access and Specialized Access, going over the cap turns the access off for everyone until you're back within it.

5. If you see **Choose who changes to Custom**, select the people who should get access. Only people with the role type "Custom" get it, and on "Custom" they have only what their custom roles give them.

6. Check that your tier's status is "Active." Select its name to see who has access.

For details, see **[assign a program to a custom role](https://support.claude.com/en/articles/17118092).**

#### Google Cloud Agent Platform

To turn on access to CVP in Google Cloud Agent Platform, repeat these steps for each project:

1. In the **[Verification Portal](https://portal.anthropic.com/programs)**, go to **[Linked accounts](https://portal.anthropic.com/link?account_source=gcp&program=cvp)** and link your project.

2. Go to **Programs** and turn on your tier.

3. In **Model Garden**, open the Claude model and accept the Advanced AI Safety Addendum.

4. Turn on data sharing for each model and location you use. Set `dataSharingEnabledProvider` to `ANTHROPIC` with Google’s `setPublisherModelConfig` API.

#### Claude Mythos on cloud providers

Access to Mythos on cloud partners starts about five business days after you’re approved for CVP. If you have a committed contract with Anthropic, your account team will send you a short form. Complete it, then accept the private offer in your cloud marketplace. We’ll provision Mythos once both steps are done.

### 2. Give each team the right tier

If you’re approved for more than one tier, treat each grant like any other privileged access. Keep each grant in its own workspace, role, or cloud account.

- **Specialized Access:** The small group whose work is still blocked in Red Team Access

- **Red Team Access:** red teamers, penetration testers, and offensive security researchers

- **Defense Access:** the rest of your security team, plus developers and other employees who do security or security-adjacent work

- **No grant:** everyone else

## Frequently asked questions

### I’m approved. Why am I still blocked?

Ask your admin to confirm they’ve assigned you access. If you use Claude Console, check that you’re in the workspace with the program applied. Then check that the work falls within your tier.

### I have Defense Access. Can I apply for a higher tier?

Yes, if you applied as a Claude Console or Claude Enterprise organization. Team organizations are limited to Defense Access. You’ll keep Defense Access while we review your application.

### Can different parts of my company have different tiers?

Yes. Each Claude organization needs its own application. Within one organization, you can assign programs by workspace (Console) or role (Enterprise). Team plans can’t split access between users.

### I work at a security firm. Does my tier cover work for clients?

Not by itself. You need a CVP tier and approval for external use, usually as a managed service.

### Can I use CVP internally if another workspace serves customers?

In Claude Console, yes. CVP applies only to the workspaces you assign it to, and it can’t be the Default workspace. Assign it to a workspace used only for internal work, and keep customer traffic in a separate workspace without CVP. To use CVP for customer traffic, you need approval for external use.

On Team plans, access applies to your whole organization, so you can’t limit it to internal work. Don’t serve customers from an organization with CVP access until we’ve approved that service or product for external use.

### Why is access on Amazon Bedrock limited?

Bedrock doesn’t yet support human review of automated safety flags, which CVP requires by default. For now, CVP on Bedrock is available only to organizations with a data retention exemption for Claude Fable or Claude Mythos models that covers CVP. We're working to expand CVP to more Bedrock customers. To check whether your exemption covers CVP, contact your account team.

### How do usage limits work for Claude Mythos models?

Mythos models follow the same usage rules as Claude Fable models.

- **Pro plan:** Mythos models are available only with usage credits.

- **Max and Ultra plans:** Mythos and Fable models share up to 50% of your weekly usage limit. This usage also counts toward your regular usage limits. After that, you can continue with usage credits, if they’re turned on, or switch to another model.

### Can I download a copy of my application?

Yes. You can download your application and terms as a PDF from the program page in the Verification Portal.

### Can I add more people after I’m approved?

Yes. You don’t need to reapply. Your admin adds them to the workspace (Console) or custom role (Enterprise) that has the program, up to your tier’s limit. For Red Team Access and Specialized Access, you can add only people on the team named in your application. Everyone you add must meet your tier’s security requirements.

### Can I add another cloud account after I’m approved?

Yes. Link the new account to the same Anthropic organization in the Verification Portal. You don’t need a new application. On Amazon Bedrock and Google Cloud Agent Platform, you also need to turn on your tier for the new account.

### Does CVP change safeguards outside of cybersecurity?

No. CVP adjusts only our cyber safeguards. Our safeguards from other domains like research biology and cryptanalysis still apply in every tier. Our **[Usage Policy](https://www.anthropic.com/legal/aup)** still applies in full.

### Can I change or cancel my application after I submit it?

No. You can review and edit your answers until you submit, but you can’t edit or cancel an application after that. If you’re not approved, you can reapply after seven days.

### I was approved on the wrong organization. What should I do?

Apply again from the organization where you’ll use CVP, or ask your account team for help.


Source: https://support.claude.com/en/articles/15171100-age-assurance-on-claude

# Age assurance on Claude

Claude, our consumer product, is only available to people over 18 years. You’ll need to confirm you’re 18 or over while setting up an account. When we detect signals that you may be under 18, we'll ask you to verify your age before you can continue using Claude.

## How this works

We have safety systems in place to detect if people under 18 may be using Claude and we’ll disable accounts based on indicators of minor activity.

You’ll have the option to verify your age using one of our third-party age verification providers, Yoti or Persona. A link for verification will be provided in the notification email. If you pass the age verification process, your account will be reinstated.

## Accepted age verification methods

There are several ways to confirm you're 18 or over. Available options may vary:

- Facial age estimation: Take a selfie and the provider’s technology estimates your age. No ID document needed to start. You may be asked for an ID if more information is needed.

- ID verification: Take a photo of your ID (such as a passport, driving license, or national ID card) and upload it from your device. Accepted IDs vary by country and provider. If you're verifying with Yoti, see their **[full list of supported documents](https://developers.yoti.com/identity-verification/supported-documents)**.

- Yoti’s Digital ID app: If you already have the Yoti app, share a verified "over 18" attribute from it.

## How we protect your data

Yoti and Persona are independently audited age verification providers for SOC2 compliance. Your selfie, document images, and any biometric information are deleted by the provider after your age is checked. Anthropic doesn't store your ID or image. We keep the result of the check and details about it, which can include the method used.


Source: https://support.claude.com/en/articles/15591275-child-safety-guidance-for-developers

# Child safety guidance for developers

## **Our commitments to child safety**

Anthropic takes a Safety by Design approach to child safety. We are signatories to **[Thorn and All Tech Is Human’s Safety by Design Principles for Generative AI](https://www.anthropic.com/news/child-safety-principles)** and report on our progress in the **[Transparency Hub](https://www.anthropic.com/transparency/voluntary-commitments)**. In practice, this means that we apply safety training designed to make our models refuse requests that sexualize or endanger minors, operate detection and monitoring systems across our services, and report apparent CSAM and other forms of child exploitation to the National Center for Missing & Exploited Children (NCMEC). Our first-party consumer services are restricted to users 18 years and older, and Claude does not produce photorealistic image or video output.

These protections apply across our platform. Because you control your product's design, user base, and content flows, you are best positioned to address risks specific to your deployment.

## **Your obligations under Anthropic's Usage Policy**

All developers building on Anthropic's API are required to comply with our **[Usage Policy](https://www.anthropic.com/aup)**, which prohibits using our products or services to compromise children's safety. This includes, among other things, creating, distributing, or promoting CSAM, including AI-generated CSAM; facilitating grooming, trafficking, sextortion, or other exploitation of a minor; and sexualizing minors in any context, including fiction or roleplay.

These obligations apply regardless of your platform's size or use case. While you may already prohibit this activity, your end users or customers may upload CSAM, elicit sexualized content involving minors, or use outputs to facilitate grooming or sextortion. You are responsible for implementing appropriate safeguards against these risks on your deployment. We monitor API usage for violations of the Usage Policy and take enforcement action consistent with our policies and legal obligations.

Additionally, if your product allows minors to interact directly with our models, please refer to our **[Guidelines for Organizations Serving Minors](https://support.claude.com/en/articles/9307344)**, which sets out the additional safeguards Anthropic requires for that audience. This guidance covers a range of possible measures, including but not limited to age verification systems, content moderation and filtering, monitoring and reporting mechanisms, and regulatory compliance and disclosure requirements.

Whether you've received a notification from Anthropic about prohibited content or are proactively building out your safeguards, the resources below can help you get oriented in standing up detection, reporting, and response infrastructure appropriate to your platform.

## **Building a child safety program**

There is no single correct architecture for a child safety program. The viable approach depends on your platform; its size; the surfaces where users can engage, submit, or generate content; and your jurisdiction. Many platforms have already built prevention and response capabilities suited to their own contexts, and the field has developed shared guidance, tooling, and reporting infrastructure that newer programs can draw on. The organizations below offer resources that many platforms use as a starting point. Anthropic does not require you to use any specific vendor or program.

**Design principles.** Thorn and All Tech Is Human have published **[Safety by Design for Generative AI](https://www.thorn.org/blog/generative-ai-principles/)**, a set of principles and practical mitigations for preventing child sexual abuse across the develop, deploy, and maintain phases of an AI product. Anthropic is a **[signatory](https://www.anthropic.com/news/child-safety-principles)** to these principles, and we encourage developers building on our models to consider them when designing their own safeguards.

**Detection & blocking services.** If your deployment allows users to upload or generate images or videos, or interact with other users, you can implement detection on your own infrastructure. Organizations may choose to build custom classifiers tailored to their threat model, though for many, a vendor or partner solution may be the more practical path. There are several providers that offer hash-matching, image, video, or text classifier solutions. For example, one widely deployed option is **[Thorn's Safer](https://safer.io/solutions/)**, which provides hash-matching against known CSAM and classifiers for novel material and grooming signals. The **[Internet Watch Foundation](https://www.iwf.org.uk/our-technology/our-services/)** (IWF) offers its member companies a **[suite of services](https://www.iwf.org.uk/our-technology/our-services/)** for detecting, blocking, and responding to CSAM on their platforms, including hash lists and a URL blocklist. The Tech Coalition's Pathways program (described below) can help companies evaluate and access detection options suited to their platform.

**Program development and operational guidance.** The **[Tech Coalition](https://technologycoalition.org/)** is an industry alliance focused on preventing online child sexual exploitation and abuse. Its free **[Pathways](https://technologycoalition.org/programs/pathways/)** program is designed for startups and small to mid-sized platforms and provides templates for building a child safety program, guidance on CSAM detection and NCMEC reporting, insight into global regulatory requirements, and support on emerging risks such as financial sextortion and AI-generated harms. Anthropic is a Tech Coalition member. You can contact the **[Tech Coalition team](mailto:md@technologycoalition.org)** for an initial consultation.

**Reporting.** US-based platforms with actual knowledge of apparent CSAM are legally required to report to **[NCMEC's CyberTipline](https://report.cybertip.org/)**. Platforms can **[register with NCMEC](https://esp.ncmec.org/registration)** to gain access to the CyberTipline reporting system, and NCMEC publishes additional **[legal resources](https://www.missingkids.org/gethelpnow/support/legalresources)** on reporting obligations. Platforms operating in other jurisdictions should consult local reporting requirements; INHOPE maintains a **[directory of national hotlines](https://www.inhope.org/EN#hotlineReferral)**. As you build your program, consider incorporating logging for the purposes of transparency reporting.

*This page is provided for informational purposes only and does not constitute legal advice or endorsement by Anthropic. Consult your own legal counsel regarding your specific obligations.*


Source: https://support.claude.com/en/articles/17202708-cyber-verification-program-security-requirements

# Cyber Verification Program Security Requirements

Customer must meet and maintain the following security requirements for each Cyber Verification Program access level that Customer holds (“**Access Level**”). These requirements apply to Approved Users and to Granted Workspaces.

## 1. All Access Levels.

1. **Security Contact.** Customer must provide Anthropic with a named security contact who may receive security and misuse alerts and is able to act on them.

2. **Incident Reporting.** Customer must report suspected breaches or misuse involving the grant to Anthropic within 72 hours, or within 24 hours for a security incident. Reporting can be done at <security@anthropic.com> or your Account team contact.

3. **Cooperation.** Customer must investigate any abuse that Anthropic identifies within 48 hours, work with Anthropic to remediate it, and respond to misuse inquiries within seven (7) days.

4. **Personal Access.** Each Approved User must sign in as themselves. Shared sign-ins, seats, sessions, and workload identities, and browser extensions or proxy tools that expose a session to other people that are not explicitly an Approved User meeting all the requirements below, are not permitted.

5. **Usage Attribution.** User profiles must remain enabled on the Granted Workspace so that requests can be attributed to a named user or workload identity.

6. **Notice of Changes.** Customer must notify Anthropic within thirty (30) days of a material change to its security posture, ownership, headquarters, or security contact.

7. **Ongoing Review.** Anthropic may request that Customer provide evidence of compliance with these Cyber Verification Program Security Requirements.

## 2. Defense Access.

1. **Multi-Factor Authentication.** At the time of Customer’s access to the CVP, all accounts that can sign in to the Granted Workspace, or hold credentials for it, must have multi-factor authentication enabled. By February 28, 2027 (the "Cutoff Date"), all such accounts must use phishing-resistant multi-factor authentication as defined in the CISA fact sheet "Implementing Phishing-Resistant MFA" and with NIST SP 800-63B-4, meaning (i) a FIDO2/WebAuthn security key, (ii) a passkey, on the device or in a password manager, or (iii) a smartcard/PIV, and email magic-link sign-in must be disabled. SMS, voice, emailed codes, authenticator-app codes, and push approvals do not qualify.

  1. **Action required:** Cyber Verification Program (CVP) participants with Defense Access must meet the updated security requirements by February 28, 2027. We're giving advance notice of this date. If the requirements aren't met by then, your CVP access will turn off until they are.

2. **Credential Management.** By the Cutoff Date, downloaded, exported, or otherwise long-lived static credentials, including API keys, must not be used to access the model. The following requirements apply to Customer based on the deployment platform(s) through which Customer accesses the model. For each applicable platform, all Approved Users and all workloads must authenticate using short-lived credentials issued and managed by that platform's native identity service.

  1. **Anthropic (first-party API and Console).** Static or long-lived API keys are not permitted, including for interactive access to Claude Console, Claude for Enterprise, Claude Code, and other Anthropic application surfaces.

  2. **Google Vertex.** Downloaded service account JSON key files are not permitted.

  3. **Amazon Web Services (Amazon Bedrock).** IAM user access key pairs (access key ID and secret access key) are not permitted, with the exception of short-term Bedrock API keys that expire within 12 hours or the length of the Bedrock session, whichever is shorter.

  4. **Microsoft Azure (Azure AI Foundry).** API keys and exported service principal client secrets or certificates are not permitted.

3. **Interim API Keys.** Until the Cutoff Date, API keys are permitted under a Defense Access grant only if each key is (i) stored in a secrets manager or password manager, (ii) assigned to a single person or workload, (iii) kept out of source code, and (iv) replaced at least every 7 days. Anthropic may limit the lifetime of API keys under a Defense Access grant to 7 days, and may disable API keys on the Granted Workspace from the Cutoff Date.

4. **Approved Users.** There is no default limit on the number of Approved Users at this Access Level.

## 3. Defense Access for Individuals.

1. Individuals are eligible for Defense Access only. Where the grant is held by an individual this section applies

  1. **Multi-Factor Authentication.** The individual must sign in to the Anthropic account that holds the grant only through Google or an equivalent identity provider. From the date access is granted, that account must have multi-factor authentication enabled. By February 28, 2027 (the "Cutoff Date"), that account must use phishing-resistant multi-factor authentication, meaning a security key, a passkey, or a smartcard/PIV, and the individual must not use email magic-link sign-in. SMS, voice, emailed codes, authenticator-app codes, and push approvals do not qualify.

    1. **Action required:** Cyber Verification Program (CVP) participants with Defense Access must meet the updated security requirements by February 28, 2027. We're giving advance notice of this date. If the requirements aren't met by then, your CVP access will turn off until they are.

  2. **Credential Management.** By the Cutoff Date, static or long-lived credentials, including API keys, must not be used to access the model. Claude Code, Claude Console, and claude.ai authenticate through OAuth. Programmatic access for workloads, where offered, must use Workload Identity Federation. Until the Cutoff Date, one API key is permitted only if it is (i) stored in a password manager or local secrets store, (ii) never shared or placed in source code, and (iii) replaced at least every 7 days. Anthropic may limit the lifetime of API keys under the grant to 7 days, and may disable API keys from the Cutoff Date.

  3. **Personal Access.** The individual is the only person who may use the access. Shared sign-ins or sessions, and browser extensions or proxy tools that expose the session to others, are not permitted.

  4. **Monitoring.** All traffic under the grant is retained and monitored. Zero data retention is not available.

  5. Of the All Access Levels requirements, Incident Reporting, Cooperation, and Ongoing Review apply to an individual.

## 4. Red Team Access.

1. **Credential Management.** The following requirements apply to Customer based on the deployment platform(s) through which Customer accesses the model. For each applicable platform, all Approved Users and all workloads must authenticate using short-lived credentials issued and managed by that platform's native identity service.

  1. **Anthropic (first-party API and Console).** Static or long-lived API keys are not permitted, including for interactive access to Claude Console, Claude for Enterprise, Claude Code, and other Anthropic application surfaces.

  2. **Google Vertex.** Downloaded service account JSON key files are not permitted.

  3. **Amazon Web Services (Amazon Bedrock).** IAM user access key pairs (access key ID and secret access key) are not permitted, with the exception of short-term Bedrock API keys that expire within 12 hours or the length of the Bedrock session, whichever is shorter.

  4. **Microsoft Azure (Azure AI Foundry).** API keys and exported service principal client secrets or certificates are not permitted.

2. **Multi-Factor Authentication.** At the time of Customer’s access to the CVP, phishing-resistant multi-factor authentication must protect (i) all accounts that can sign in to the Granted Workspace or hold credentials for it, (ii) Approved Users' accounts at Customer's identity provider, (iii) AWS, Google Cloud, or Azure identities that can call the model, (iv) administrative access to anything that issues or stores model credentials, and (v) any virtual desktop or enclave used to meet these requirements. Phishing-resistant multi-factor authentication means (i) a FIDO2/WebAuthn security key, (ii) a passkey, on the device or in a password manager, or (iii) a smartcard/PIV, consistent with the CISA fact sheet "Implementing Phishing-Resistant MFA" and NIST SP 800-63B-4. SMS, voice, emailed codes, authenticator-app codes, and push approvals do not qualify, and email magic-link sign-in must be disabled.

3. **Organization Accounts.** Approved Users must sign in with accounts on Customer's domain. Personal and webmail accounts are not permitted.

4. **Approved Users.** The Granted Workspace is limited to seventy-five (75) Approved Users who personally perform or directly supervise the work for which the grant was approved. Workload identities do not count toward that number. Customer may request additional Approved Users seats in writing (email sufficing). Only named administrators may add members, change roles, or create workload identities or credentials on the Granted Workspace.

5. **Gateways.** If Customer operates a gateway or proxy in front of the model, it must admit only Approved Users or their workload identities, use a short-lived credential of its own, and keep its logs and transcripts restricted to Approved Users and Customer's security, IT-administration, or trust-and-safety teams.

6. **Customer-Operated Credential Systems.** Credentials issued by Customer's own systems must expire within 12 hours, must be issued only after phishing-resistant multi-factor authentication (for people) or a verified workload identity (for services), and must leave no static credential on endpoints, in source code, or in shared stores. The keys and secrets that can issue model credentials must be kept in a secrets manager or key management service with access logging.

7. **Revocation.** Customer must be able to revoke any compromised credential or identity within 24 hours.

8. **Offboarding.** Customer must remove departed or reassigned Approved Users, and their workload identities, from the Granted Workspace within three (3) business days.

9. **Network Egress.** Wherever the model performs offensive or agentic work, outbound traffic must be limited to an allow-list enforced off the host, and must be logged. Workstations used only for interactive prompting may use an on-host allow-list if the agentic work itself runs in a sandbox that cannot change that list.

10. **Managed Devices.** Approved Users must reach the Granted Workspace only from devices that Customer controls that receive automatic or regularly scheduled operating-system updates, not personal devices.

11. **Background Checks.** Every Approved User, including contractors, must have passed an identity check and, where lawful, a criminal-history check. Where local law restricts criminal checks, identity, right-to-work, or employment verification is accepted. Government vetting or a clearance satisfies this requirement.

12. **Incident Procedure.** Customer must maintain a documented procedure for suspected compromise or misuse of the grant that covers credential revocation and seat suspension.

13. **Government Entities.** A FISMA Authority to Operate with an annual independent Inspector General assessment against NIST SP 800-53, or an equivalent national scheme, satisfies the Managed Devices, Background Checks, and Incident Procedure requirements. All other requirements continue to apply.

## 5. Specialized Access.

1. **Multi-Factor Authentication.** At the time of Customer’s access to the CVP, phishing-resistant multi-factor authentication must protect (i) all accounts that can sign in to the Granted Workspace or hold credentials for it, (ii) Approved Users' accounts at Customer's identity provider, (iii) AWS, Google Cloud, or Azure identities that can call the model, (iv) administrative access to anything that issues or stores model credentials, and (v) any virtual desktop or enclave used to meet these requirements. Phishing-resistant multi-factor authentication means (i) a FIDO2/WebAuthn security key, (ii) a passkey, on the device or in a password manager, or (iii) a smartcard/PIV, consistent with the CISA fact sheet "Implementing Phishing-Resistant MFA" and NIST SP 800-63B-4. SMS, voice, emailed codes, authenticator-app codes, and push approvals do not qualify, and email magic-link sign-in must be disabled.

2. **Credential Management.** The following requirements apply to Customer based on the deployment platform(s) through which Customer accesses the model. For each applicable platform, all Approved Users and all workloads must authenticate using short-lived credentials issued and managed by that platform's native identity service.

  1. **Anthropic (first-party API and Console).** Static or long-lived API keys are not permitted, including for interactive access to Claude Console, Claude for Enterprise, Claude Code, and other Anthropic application surfaces.

  2. **Google Vertex.** Downloaded service account JSON key files are not permitted.

  3. **Amazon Web Services (Amazon Bedrock).** IAM user access key pairs (access key ID and secret access key) are not permitted, with the exception of short-term Bedrock API keys that expire within 12 hours or the length of the Bedrock session, whichever is shorter.

  4. **Microsoft Azure (Azure AI Foundry).** API keys and exported service principal client secrets or certificates are not permitted.

3. **Single Sign-On and Organization Accounts.** Approved Users must sign in with accounts on Customer's own domain. Approved Users must sign in with organization-domain identities federated through Customer's single sign-on. Personal, webmail, and non-federated accounts are not permitted.

4. **Approved Users.** The Granted Workspace is limited to 25 Approved Users who personally perform or directly supervise the work for which the grant was approved. Workload identities do not count toward that number. Customer may request additional Approved Users seats in writing (email sufficing). Only named administrators may add members, change roles, or create workload identities or credentials on the Granted Workspace.

5. **Gateways.** If Customer operates a gateway or proxy in front of the model, it must admit only Approved Users or their workload identities, use a short-lived credential of its own, and keep its logs and transcripts restricted to Approved Users and Customer's security, IT-administration, or trust-and-safety teams.

6. **Customer-Operated Credential Systems.** Credentials issued by Customer's own systems must expire within 12 hours, must be issued only after phishing-resistant multi-factor authentication (for people) or a verified workload identity (for services), and must leave no static credential on endpoints, in source code, or in shared stores. The keys and secrets that can issue model credentials must be kept in a secrets manager or key management service with access logging.

7. **Revocation.** Customer must be able to revoke any compromised credential or identity within 24 hours.

8. **Offboarding.** Customer must remove departed or reassigned Approved Users, and their workload identities, from the Granted Workspace within 3 business days.

9. **Network Egress.** Wherever the model performs offensive or agentic work, outbound traffic must be limited to an allow-list enforced off the host, and must be logged. Workstations used only for interactive prompting may use an on-host allow-list if the agentic work itself runs in a sandbox that cannot change that list.

10. **Managed Devices and Malware Protection.** Approved Users must reach the Granted Workspace only from devices that Customer controls, not personal devices, and that receive automatic or regularly scheduled operating-system updates. Every device an Approved User uses to reach the Granted Workspace must be managed by Customer and must run application allow-listing or deny-listing in enforce mode, or an endpoint detection and response agent in block or prevent mode. A managed virtual desktop or enclave that meets this standard also qualifies.

11. **Background Checks.** Every Approved User, including contractors, must have passed an identity check and, where lawful, a criminal-history check. Where local law restricts criminal checks, identity, right-to-work, or employment verification is accepted. Government vetting or a clearance satisfies this requirement.

12. **Incident Procedure.** Customer must maintain a documented procedure for suspected compromise or misuse of the grant that covers credential revocation, seat suspension, and notifying Anthropic.

13. **Government Entities.** A FISMA Authority to Operate with an annual independent Inspector General assessment against NIST SP 800-53, or an equivalent national scheme, satisfies the Managed Devices and Malware Protection, Background Checks, and Incident Procedure requirements. All other requirements continue to apply.


Source: https://support.claude.com/en/articles/18991323-anthropic-cyber-defender-program-requirements

# Anthropic Cyber Defender Program Requirements

**Version:** 1.0 | **Effective date:** November 16, 2026

These requirements apply to organizations approved to offer managed services or constrained products through the Cyber Verification Program (CVP). For what you can apply for today, see **[External use: what to prepare](https://support.claude.com/en/articles/14604842-cyber-verification-program#h_fccb1d0db6)** in **[Cyber Verification Program](https://support.claude.com/en/articles/14604842-cyber-verification-program)**.

These Cyber Defender Program Requirements (the "**Program Requirements**") are provided by Anthropic under Section 9 of the Anthropic Cyber Defender Partner Addendum (the "**Addendum**") and are incorporated by reference. These Program Requirements supplement the Addendum. In the event of a conflict, the Addendum controls, except that these Program Requirements may impose additional or more specific requirements that do not reduce Customer's obligations under the Addendum. Capitalized terms not defined here have the meanings given in the Addendum or the Agreement. These Program Requirements are Anthropic's Confidential Information.

## A. Scope and Applicability

1. **Customer Requirements.** Customer must meet and maintain each requirement that corresponds to (i) the type of Program Offering identified in its Offering Approval, and (ii) the Program Models and Access Tiers identified in its Offering Approval. If a Program Offering is approved under more than one offering type, each applicable section applies.

2. **Updates.** Anthropic may update these Program Requirements as provided in Section 9(b) of the Addendum. Each version states its effective date. Unless the notice of update states otherwise, a prior version continues to apply to a Program Offering during any transition period provided under Section 9(b) of the Addendum.

## B. Requirements for All Program Offerings

With respect to the Program Offering and its participation in the Program, Customer must meet (i) the "Cyber Verification Program Security Requirements" set forth in the Cyber Verification Program Addendum that apply to the access tier at which Customer makes the Program Model available in the Program Offering, and (ii) additional written security requirements provided by Anthropic to Customer in connection with any other Program Model.

## C. Managed Services

*With respect to Program Offerings that are Managed Services, Customer must implement and maintain the following additional security controls at all times:*

1. **Customer verification.** Customer verifies the identity and legitimacy of each approved End Customer and holds written client authorization for the systems in scope before any engagement.

2. **Engagement scoping.** Each engagement documents the Approved End Customer, authorized scope, and dates, available to Anthropic on request; model use outside a registered engagement or for explicit internal security efforts is treated as out-of-scope traffic.

3. **Deliverables Only.** Approved End Customers receive finished artifacts (reports, findings, PRs); no direct model access, transcripts, or raw model output.

## D. Constrained Offerings

*For purposes of these Program Requirements, a "Defensive Constrained Offering" is a Constrained Offering that makes a Program Model available at the Defense Access tier, and an "Offensive Constrained Offering" is a Constrained Offering that makes a Program Model available above the Defense Access tier (the Red Team Access or Specialized Access tier). The access tier for each Program Offering is stated in its Offering Approval. Additional requirements apply to Offensive Constrained Offerings depending on the product. Anthropic will provide them in writing before issuing an Offering Approval, and Customer must meet and maintain them.*

1. **Tenant isolation.** Customer shall logically isolate each Approved End Customer's Inputs, Outputs, files, artifacts, and model context (including any session, memory, cache, retrieval index, and tool or agent state used with a Program Model) from those of every other Approved End Customer, such that no Approved End Customer's data or activity can reach a Program Model invocation made for, or affect any Output or deliverable provided to, another Approved End Customer.

2. **Vulnerability management.** Customer will maintain a documented vulnerability management program covering the Constrained Offering that is consistent with industry standards.

3. **Misuse monitoring.** Customer will log each Program Model invocation in a manner attributable to the relevant Approved End Customer and individual user, retain such logs for at least 90 days, and continuously monitor the Constrained Offering for misuse. Customer will attach a unique identifier for the relevant Approved End Customer to each Program Model request. If identifiers are not configured by Approved End Customer, Customer acknowledges that Anthropic may need to suspend Program Model access for the entire Program Offering, instead of for an individual Approved End Customer, to address suspected misuse. Without limiting Section 6 of the Addendum, for each misuse or safety signal that Anthropic provides to Customer (including signals generated by Anthropic's automated review systems), Customer will (A) begin review within 48 hours, and (B) within 7 days, mitigate the underlying activity (including by suspending the relevant Approved End Customer or user where warranted) and deliver to Anthropic a written disposition describing its findings and, where relevant, mitigation actions taken.

4. **Resilience.** Customer will design and operate the Constrained Offering so that its availability to Approved End Customers does not depend on uninterrupted access to a Program Model, including by failing over to a Claude model that is not a Program Model.

5. **Penetration testing.** *This applies to an (i) Offensive Constrained Offering and (ii) Defensive Constrained Offering that operates under a data retention exemption.* Customer will engage a qualified independent third-party, or an internal red team that is independent of the team that builds the applicable Constrained Offering, to penetration test the applicable Constrained Offering, with a scope that Anthropic provides and that expressly includes attempts to obtain unconstrained model access, and will remediate all High and Critical vulnerabilities before general availability of the applicable Constrained Offering (or of any material change to it). Ongoing findings found through subsequent testing or operational reports, including bug bounties or scans, shall be remediated per Customer's vulnerability management program. Customer will provide Anthropic the executive summary, all findings within the foregoing scope, and evidence of remediation before general availability.

6. **Threat model.** *This applies to an Offensive Constrained Offering only.* Customer will maintain a written threat model for the Offensive Constrained Offering that identifies reasonably foreseeable vectors for misuse of a Program Model through the Offensive Constrained Offering (including compromise of credentials capable of invoking a Program Model, and use for other than cyber-defensive purposes) and maps each vector to the preventive and detective controls. Customer will update the threat model at least annually and before any material change, and provide it to Anthropic with each submission.

## E. Access Tier Requirements Summary

*The table is a summary, and the full requirements above still apply.*

| **Access tier**    | **Managed Services**                                                                                                                                                                                                                                                                                                                | **Constrained Offering**                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Defense Access     | **[CVP security requirements for Defense Access](https://support.claude.com/en/articles/17202708-cyber-verification-program-security-requirements)**<br>Short-lived credentials<br>Verified customer with written authorization<br>Record of each engagement<br>Finished deliverables only                                          | **[CVP security requirements for Defense Access](https://support.claude.com/en/articles/17202708-cyber-verification-program-security-requirements)**<br>Defense Access only<br>Separate workspace or cloud account<br>Data retention on (if exempt, pen test before general availability)<br>Short-lived credentials<br>Vulnerability management<br>Misuse logging and monitoring<br>Fallback if model access is suspended                                                               |
| Red Team Access    | **[CVP security requirements for Red Team Access](https://support.claude.com/en/articles/17202708-cyber-verification-program-security-requirements)**<br>Verified customer with written authorization<br>Record of each engagement<br>Finished deliverables only<br>Test only systems the customer owns or is authorized to test    | **[CVP security requirements for Red Team Access](https://support.claude.com/en/articles/17202708-cyber-verification-program-security-requirements)**<br>Customer data kept separate<br>Vulnerability management<br>Misuse logging and monitoring<br>Fallback if model access is suspended<br>Pen test before general availability<br>Written threat model<br>Formal review for productizing with Red Team Access capability and any added requirements Anthropic sends in writing       |
| Specialized Access | **[CVP security requirements for Specialized Access](https://support.claude.com/en/articles/17202708-cyber-verification-program-security-requirements)**<br>Verified customer with written authorization<br>Record of each engagement<br>Finished deliverables only<br>Test only systems the customer owns or is authorized to test | **[CVP security requirements for Specialized Access](https://support.claude.com/en/articles/17202708-cyber-verification-program-security-requirements)**<br>Customer data kept separate<br>Vulnerability management<br>Misuse logging and monitoring<br>Fallback if model access is suspended<br>Pen test before general availability<br>Written threat model<br>Formal review for productizing with Specialized Access capability and any added requirements Anthropic sends in writing |

## F. Version History

| **Version** | **Effective date** | **Summary of changes** |
| ----------- | ------------------ | ---------------------- |
| 1.0         | 11.16.2026         | Initial version.       |
