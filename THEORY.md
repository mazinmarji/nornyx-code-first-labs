<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Nornyx by Example - Code-First Beginner-to-Hero Training

_Full Python A/B labs for AI assistants, agentic AI, AI governance, and Nornyx_

The complete theory for all 34 labs, generated from `theory/course.yaml`.
Every lab's page is also printed beside the lab when you run it:

```bash
python labs.py run 07
```

## Pinned baseline

| | |
|---|---|
| Repository | `mazinmarji/nornyx` |
| Commit | `9a652377d394e4a13faf70f7d5b41dfb43a037af` |
| Nornyx core | 1.11.0 |
| `nornyx.agentic` SPI | 1.2 |
| `nornyx-agentic-adapters` | 0.3.x |
| CrewAI | 1.15.4 |
| LangGraph | 1.2.2 |

The commit is pinned because several advanced labs consume canonical
repository fixtures. A moving source would silently change the exercise.

## The four things this course keeps separate

1. Nornyx declaration/check/generation - design-time governance.
2. Application code - the program that actually sends context or performs work.
3. Cooperative runtime enforcement - nornyx.agentic plus supported adapters on declared wrapped surfaces.
4. Evidence validation - validation of supplied records, not attestation that the runtime told the truth.

Most confusion about AI governance comes from collapsing these four into one
sentence. Every lab states which of them it is exercising.

## The teaching pattern

- QUESTION - a governance question with a real answer, stated up front.
- VARIANT A - run the ungoverned path and observe a concrete outcome.
- VARIANT B - run the governed path, using Nornyx only where it owns a real control surface.
- OBSERVE - a side-effect count, exit code, typed decision, hash, or evidence report decides the outcome.
- LIMIT - state what Nornyx proved and what stayed an application, PEP, framework, or human responsibility.

## Assurance boundary

The single most important table in the course. Read it before Part IV.

| Question/concern | Nornyx Core / SPI | Application / framework / PEP / operator |
|---|---|---|
| Which files/rules are authoritative? | Declare/check/generate | Place/consume controls correctly |
| Should a capability be allowed? | Authorizer typed decision | PEP/adapter enforces before action |
| Who is the real process/user? | Not authenticated by Nornyx | Identity provider / runtime |
| Should a human approval be accepted? | Validate supplied role/action/evidence/revision/time assertion | Approval UI + human authentication |
| Did the business callable actually run? | Evidence may record an observation | Runtime/ledger/independent monitor knows execution |
| Is supplied evidence structurally valid? | Validate against exact contract/lock/revision | Producer supplies records |
| Is the runtime evidence true? | Not attested | Independent assurance/attestation if required |
| Deploy, sandbox, IAM, gateway enforcement? | Out of Core scope | Cloud/runtime/enterprise enforcement layer |

## Decision effects

ALLOW executes only if the enforcement surface chooses to execute; DENY must not execute; APPROVAL_REQUIRED means the operation remains blocked until a valid human prerequisite is supplied.

## Course map

| Lab | Level | Title | Needs |
|---|---|---|---|
| [00](lab_00_ai_assistant/THEORY.md) | Beginner | Your First AI Assistant: Prompt, Context, and Output | cli |
| [01](lab_01_agent_tools/THEORY.md) | Beginner | From Assistant to Agent: Tools Create Side Effects | - |
| [02](lab_02_one_source/THEORY.md) | Beginner | One Source of Truth: Stop Governance Artifacts from Drifting | cli |
| [03](lab_03_control_stack/THEORY.md) | Beginner | Understand the Nornyx Control Stack | cli |
| [04](lab_04_context_trust/THEORY.md) | Beginner+ | Context Trust and Prompt Injection | cli |
| [05](lab_05_secret_boundary/THEORY.md) | Beginner+ | Keep Secrets Out of Model Context | cli |
| [06](lab_06_least_privilege/THEORY.md) | Beginner+ | Skills and Least Privilege for Coding Agents | cli |
| [07](lab_07_harness_flow/THEORY.md) | Intermediate | Harness Flow: Tests Before Completion | cli |
| [08](lab_08_evaluations/THEORY.md) | Intermediate | Evaluations, Thresholds, and Dataset Integrity | cli, source_repo |
| [09](lab_09_evidence/THEORY.md) | Intermediate | Evidence Packs and Approval Readiness | source_repo |
| [10](lab_10_ci_drift/THEORY.md) | Intermediate | Drift Gates in Pre-Commit and CI | cli |
| [11](lab_11_workspace/THEORY.md) | Intermediate | Shared Policy Across Many Repositories | cli |
| [12](lab_12_package_scan/THEORY.md) | Intermediate | Scan an Untrusted Package Without Executing It | cli |
| [13](lab_13_claims_vs_evidence/THEORY.md) | Intermediate | Compare Package Claims with Observed Evidence | cli |
| [14](lab_14_radar/THEORY.md) | Intermediate | Radar: Discover Governable Units | cli |
| [15](lab_15_register_lock/THEORY.md) | Intermediate | Register and Hash-Lock Existing Artifacts | cli, source_repo |
| [16](lab_16_external_evidence/THEORY.md) | Intermediate | Import External SBOM and Secret-Scan Evidence | cli |
| [17](lab_17_identity_capability/THEORY.md) | Advanced | Declare Identities and Capabilities | cli, source_repo, spi |
| [18](lab_18_membership_zones/THEORY.md) | Advanced | Memberships and Trust Zones | cli, source_repo, spi |
| [19](lab_19_data_sharing/THEORY.md) | Advanced | Control Data Sharing Across Zones | cli, source_repo, spi |
| [20](lab_20_delegation/THEORY.md) | Advanced | Bounded Delegation | cli, source_repo, spi |
| [21](lab_21_handoff/THEORY.md) | Advanced | Handoff Transfers Responsibility, Not Authority | cli, source_repo, spi |
| [22](lab_22_human_approval/THEORY.md) | Advanced | Human Approval: Role, Action, Evidence, Revision, and Time | cli, source_repo, spi |
| [23](lab_23_revocation_time/THEORY.md) | Advanced | Revocation and Temporal Validity | cli, source_repo, spi |
| [24](lab_24_agentic_lock/THEORY.md) | Advanced | Generate Agentic Controls and Verify the Network Lock | cli, source_repo |
| [25](lab_25_authorization_spi/THEORY.md) | Advanced | Framework-Neutral Authorization SPI | cli, source_repo, spi |
| [26](lab_26_crewai/THEORY.md) | Hero | CrewAI: Govern a Synchronous Tool | cli, source_repo, spi, adapters, crewai |
| [27](lab_27_langgraph/THEORY.md) | Hero | LangGraph: Govern Synchronous StateGraph Nodes | cli, source_repo, spi, adapters, langgraph |
| [28](lab_28_runtime_evidence/THEORY.md) | Hero | Validate Runtime-Event Evidence | cli, source_repo, spi |
| [29](lab_29_occurrences_resume/THEORY.md) | Hero | Occurrences, Retries, Loops, Parallel Branches, and Resume | cli, source_repo, spi |
| [30](lab_30_conformance_bypass/THEORY.md) | Hero | Negative Controls, Bypass, and Runtime Conformance | adapters |
| [31](lab_31_authzen/THEORY.md) | Hero | OpenID AuthZEN Interoperability | cli, source_repo, spi |
| [32](lab_32_hyperscaler_neutral/THEORY.md) | Hero | Hyperscaler-Neutral Governance Strategy | cli, source_repo, spi |
| [33](lab_33_capstone/THEORY.md) | Hero | Capstone: Build the Governed Acme AI Service Platform | cli, source_repo, spi |

## Part I - FOUNDATIONS

### Lab 00 - Your First AI Assistant: Prompt, Context, and Output

_Authority is a property of the pipeline, not of the text._

- **Question.** Can an AI assistant safely decide which input is authoritative?
- **Answer.** No. A model can consume trusted and untrusted text alike; authority must be declared outside the model and the application must honor that boundary.
- **Nornyx does.** Nornyx validates the context authority/taint declaration, generates control artifacts, and builds the context pack. The Python application still decides what is actually sent to the model.
- **Observe.** The governed run keeps hostile external text out of the authoritative model context.
- **Do not overclaim.** A valid contract does not prove the model answer is true or that a runtime used the generated context correctly.
- Full page: [`lab_00_ai_assistant/THEORY.md`](lab_00_ai_assistant/THEORY.md)

### Lab 01 - From Assistant to Agent: Tools Create Side Effects

_A chatbot's worst case is a wrong sentence. An agent's worst case is a wrong transaction._

- **Question.** What changes when an AI can call a function that changes state?
- **Answer.** The problem moves from response quality to consequential authority: a bad answer is text, but a bad tool call can create a real side effect.
- **Nornyx does.** This lab introduces the side-effect ledger before runtime Nornyx authorization. Nornyx runtime enforcement is deliberately deferred until the reader understands the business boundary.
- **Observe.** Variant A executes a refund; the bounded design produces only a proposal.
- **Do not overclaim.** Capability splitting alone is architecture, not enforcement. A direct call still bypasses it.
- Full page: [`lab_01_agent_tools/THEORY.md`](lab_01_agent_tools/THEORY.md)

### Lab 02 - One Source of Truth: Stop Governance Artifacts from Drifting

_Two hand-written control files will eventually disagree; a generator cannot._

- **Question.** How do we stop AGENTS.md, policy.yaml, harness rules, and evidence requirements from disagreeing?
- **Answer.** Make the .nyx contract the checked source, regenerate controls, and fail on drift.
- **Nornyx does.** Nornyx check validates the contract, generate creates deterministic control artifacts, and drift detects any added, removed, or changed generated artifact.
- **Observe.** The initial drift check passes; a manual edit to policy.yaml makes the drift gate fail.
- **Do not overclaim.** Nornyx does not execute tests, merge code, or force a repository to require CI.
- Full page: [`lab_02_one_source/THEORY.md`](lab_02_one_source/THEORY.md)

### Lab 03 - Understand the Nornyx Control Stack

_Nornyx is a specification and generation layer. It is not the thing that runs your agent._

- **Question.** Is Nornyx an agent runtime?
- **Answer.** No. It is an executable specification/check/generation layer, with optional cooperative authorization and evidence validation surfaces.
- **Nornyx does.** The lab runs check, generate, and context-build to make the separation between declarations, generated controls, application execution, and evidence concrete.
- **Observe.** The generated artifact set is enumerated from a single contract.
- **Do not overclaim.** Generated files only matter when downstream tools actually consume them.
- Full page: [`lab_03_control_stack/THEORY.md`](lab_03_control_stack/THEORY.md)

## Part II - AI SOFTWARE DELIVERY GOVERNANCE

### Lab 04 - Context Trust and Prompt Injection

_Untrusted text can be useful input. It must never become policy._

- **Question.** Can prompt injection redefine governance policy?
- **Answer.** It can influence a naive model, but it should never become authoritative governance input.
- **Nornyx does.** Nornyx validates authority and taint. The application enforces the final context assembly boundary.
- **Observe.** The naive variant outputs ALLOW; the governed context yields REVIEW_REQUIRED.
- **Do not overclaim.** Nornyx does not intercept every prompt at a model gateway.
- Full page: [`lab_04_context_trust/THEORY.md`](lab_04_context_trust/THEORY.md)

### Lab 05 - Keep Secrets Out of Model Context

_The cheapest way to not leak a secret is to never put it in the context._

- **Question.** How do we prevent a local .env or credential file from entering model context?
- **Answer.** Exclude secret-bearing paths from the declared context and gate the context pack before model use.
- **Nornyx does.** Nornyx context-build produces a provenance-hashed context pack from the validated declaration.
- **Observe.** The generated context does not contain the demo secret value.
- **Do not overclaim.** Pattern exclusion and policy declaration are not a secrets manager and do not revoke leaked credentials.
- Full page: [`lab_05_secret_boundary/THEORY.md`](lab_05_secret_boundary/THEORY.md)

### Lab 06 - Skills and Least Privilege for Coding Agents

_Every tool in the process is reachable unless something refuses to hand it over._

- **Question.** Should a coding agent see every tool available in the process?
- **Answer.** No. Bind the agent to only the skills needed for its bounded role.
- **Nornyx does.** Nornyx validates the agent-to-skill declaration; this training application demonstrates an explicit tool registry that enforces that validated declaration.
- **Observe.** ProdDeploy is present in the process but inaccessible to the Builder.
- **Do not overclaim.** The training registry is application enforcement; Nornyx Core is not a mandatory process sandbox.
- Full page: [`lab_06_least_privilege/THEORY.md`](lab_06_least_privilege/THEORY.md)

### Lab 07 - Harness Flow: Tests Before Completion

_'Done' is a claim. A recorded sequence of steps is evidence._

- **Question.** How do we prevent an agent from declaring completion before tests and evidence?
- **Answer.** Declare the required flow and have an execution harness enforce the validated order.
- **Nornyx does.** Nornyx validates the harness declaration; the Python HarnessExecutor is responsible for executing implement -> tests -> evidence.
- **Observe.** Variant A completes with zero test runs; Variant B records tests and evidence before completion.
- **Do not overclaim.** A declarative harness does not itself start pytest or stop a rogue process.
- Full page: [`lab_07_harness_flow/THEORY.md`](lab_07_harness_flow/THEORY.md)

### Lab 08 - Evaluations, Thresholds, and Dataset Integrity

_A cherry-picked demo is not a threshold, and a threshold you cannot reproduce is not a gate._

- **Question.** Is a good-looking demo enough to promote an AI system?
- **Answer.** No. Promotion needs declared metrics, datasets, integrity constraints, and reproducible evidence.
- **Nornyx does.** Nornyx imports an external evaluation result and evaluates it against the contract; it does not execute Promptfoo itself.
- **Observe.** The canonical support evaluation is imported and checked against declared thresholds.
- **Do not overclaim.** An imported evaluator report can still be false; Nornyx validates structure/binding, not the evaluator's honesty.
- Full page: [`lab_08_evaluations/THEORY.md`](lab_08_evaluations/THEORY.md)

### Lab 09 - Evidence Packs and Approval Readiness

_An approval that points at nothing is a signature on a blank page._

- **Question.** What should a human approve: a story, or concrete evidence?
- **Answer.** Concrete, identifiable, revision-bound evidence.
- **Nornyx does.** This lab uses the canonical Nornyx support-network evidence files and demonstrates content hashing before approval.
- **Observe.** Evidence files get stable SHA-256 identities and the contract carries a subject revision.
- **Do not overclaim.** Hashes prove content binding, not that the event/review actually happened.
- Full page: [`lab_09_evidence/THEORY.md`](lab_09_evidence/THEORY.md)

### Lab 10 - Drift Gates in Pre-Commit and CI

_A rule nobody is required to pass is a suggestion._

- **Question.** When does a governance rule become operational in software delivery?
- **Answer.** When a required delivery gate checks it and blocks nonconforming changes.
- **Nornyx does.** Nornyx check + drift become CI conditions; branch protection remains repository/platform responsibility.
- **Observe.** The CI function returns true before tampering and false after generated AGENTS.md is changed.
- **Do not overclaim.** A bypassed or non-required CI job cannot protect the repository.
- Full page: [`lab_10_ci_drift/THEORY.md`](lab_10_ci_drift/THEORY.md)

### Lab 11 - Shared Policy Across Many Repositories

_Org policy belongs above the repositories it governs._

- **Question.** How can one organization standard remain consistent across multiple repositories?
- **Answer.** Declare the policy once in a workspace manifest, check members, and propagate changes through reviewable diffs.
- **Nornyx does.** workspace-check detects divergence; --write updates matching member policy blocks.
- **Observe.** One member intentionally diverges, the check fails, sync repairs it, and the check passes.
- **Do not overclaim.** The workspace model is local/offline governance, not a hosted enterprise policy distribution service.
- Full page: [`lab_11_workspace/THEORY.md`](lab_11_workspace/THEORY.md)

## Part III - GOVERNED PACKAGES AND EVIDENCE

### Lab 12 - Scan an Untrusted Package Without Executing It

_Reading a package should not be the same act as running it._

- **Question.** How do we inspect an agent kit, plugin, or MCP bundle without triggering it?
- **Answer.** Treat it as inert input: inventory, hash, and risk-surface the bytes before deciding whether it may be used.
- **Nornyx does.** nornyx package scan is local and non-executing.
- **Observe.** Importing the demo plugin creates a side effect; scanning the same directory does not.
- **Do not overclaim.** A scan does not prove the package is safe, and a package may behave differently after installation.
- Full page: [`lab_12_package_scan/THEORY.md`](lab_12_package_scan/THEORY.md)

### Lab 13 - Compare Package Claims with Observed Evidence

_A README is a marketing claim until an artifact contradicts it._

- **Question.** Should README claims such as docs-only or no-network be trusted?
- **Answer.** No. Treat them as untrusted claims and compare them with observed files, hooks, endpoints, and hashes.
- **Nornyx does.** The package scanner emits claim-vs-evidence reporting.
- **Observe.** The demo package claims no execution/network while containing a postinstall script and MCP command.
- **Do not overclaim.** Static evidence cannot prove all runtime behavior.
- Full page: [`lab_13_claims_vs_evidence/THEORY.md`](lab_13_claims_vs_evidence/THEORY.md)

### Lab 14 - Radar: Discover Governable Units

_Discovery is the beginning of governance, not a substitute for it._

- **Question.** How can Nornyx help discover what should be governed in an unfamiliar repository?
- **Answer.** Radar can surface candidate governable units and suggest a contract without approving or executing them.
- **Nornyx does.** nornyx package radar scans a repository and can emit a suggested .nyx.
- **Observe.** A report and suggested contract are produced from a repo containing an agent, MCP definition, and deploy script.
- **Do not overclaim.** Radar output is advisory and requires review.
- Full page: [`lab_14_radar/THEORY.md`](lab_14_radar/THEORY.md)

### Lab 15 - Register and Hash-Lock Existing Artifacts

_Reviewing a filename is not reviewing a file._

- **Question.** How do we bring already-existing artifacts under governance?
- **Answer.** Register them as inert artifacts, bind their identity by hash, and validate the registered package.
- **Nornyx does.** package register + validate creates portable governed metadata and source-drift checks when the source remains available.
- **Observe.** The package validates after registration; a later source edit becomes detectable.
- **Do not overclaim.** Registration does not install or execute the artifacts.
- Full page: [`lab_15_register_lock/THEORY.md`](lab_15_register_lock/THEORY.md)

### Lab 16 - Import External SBOM and Secret-Scan Evidence

_Nornyx normalises other people's evidence; it does not become their scanner._

- **Question.** Do we need to replace specialist scanners to use Nornyx?
- **Answer.** No. Specialist reports can be normalized into Nornyx evidence while remaining separate tools.
- **Nornyx does.** package evidence import supports Syft-like SBOM and Gitleaks-like secret-scan evidence.
- **Observe.** Two local reports are normalized into external-evidence artifacts.
- **Do not overclaim.** Imported evidence inherits the limitations and truthfulness of its producer.
- Full page: [`lab_16_external_evidence/THEORY.md`](lab_16_external_evidence/THEORY.md)

## Part IV - AGENTIC NETWORK GOVERNANCE

### Lab 17 - Declare Identities and Capabilities

_A role name is a string. Authority is a computed decision._

- **Question.** Is an agent name or framework role enough to prove what it may do?
- **Answer.** No. Identity and capability holdings must be explicit and evaluated against effective governance.
- **Nornyx does.** The lock-verified Authorizer evaluates CapabilityRequest values against identities, memberships, direct holdings, and delegation.
- **Observe.** RefundAgent receives refund-proposal capability via delegation; PolicyAdvisor is denied the same capability.
- **Do not overclaim.** The SPI does not authenticate the real process claiming an identity.
- Full page: [`lab_17_identity_capability/THEORY.md`](lab_17_identity_capability/THEORY.md)

### Lab 18 - Memberships and Trust Zones

_A destination existing is not permission to go there._

- **Question.** Can an agent cross a boundary merely because the destination exists?
- **Answer.** No. Source membership, declared transition, gate semantics, and sometimes approval are required.
- **Nornyx does.** ZoneCrossingRequest produces typed ALLOW/DENY/APPROVAL_REQUIRED decisions.
- **Observe.** The declared external crossing requires approval; a crossing from a zone without membership is denied.
- **Do not overclaim.** A decision is cooperative unless a PEP/adapter actually enforces it.
- Full page: [`lab_18_membership_zones/THEORY.md`](lab_18_membership_zones/THEORY.md)

### Lab 19 - Control Data Sharing Across Zones

_Being allowed to read something is not being allowed to forward it._

- **Question.** Can an authorized agent share any data it can read?
- **Answer.** No. Sharing has its own allowlists, and sensitive categories are never shareable.
- **Nornyx does.** DataShareRequest evaluates categories against trust-zone allowlists and the closed sensitive set.
- **Observe.** declared_policy is allowed internally; tokens is denied with SENSITIVE_SHARING.
- **Do not overclaim.** Classification labels are producer assertions; Nornyx does not inspect every payload semantically.
- Full page: [`lab_19_data_sharing/THEORY.md`](lab_19_data_sharing/THEORY.md)

### Lab 20 - Bounded Delegation

_Delegation is a bounded, dated, revocable grant - not inheritance._

- **Question.** How can one agent temporarily grant another a bounded capability?
- **Answer.** Use an explicit delegation with purpose, scope, validity window, depth, gates, evidence, and onward-delegation rules.
- **Nornyx does.** DelegationRequest validates the delegation; CapabilityRequest exposes delegation as the decision basis.
- **Observe.** The canonical refund delegation is ALLOW and its capability decision names the delegation basis.
- **Do not overclaim.** Delegation is not process identity authentication or unrestricted role inheritance.
- Full page: [`lab_20_delegation/THEORY.md`](lab_20_delegation/THEORY.md)

### Lab 21 - Handoff Transfers Responsibility, Not Authority

_Passing the work does not pass the permission._

- **Question.** Does handing a task to another agent transfer the sender's authority?
- **Answer.** No. The target must independently possess every capability required by the handoff.
- **Nornyx does.** HandoffRequest validates the declared handoff and checks target authority.
- **Observe.** The escalation agent holds the escalation capability; the refund agent does not gain it merely because handoffs exist.
- **Do not overclaim.** The SPI authorizes declared handoff semantics; frameworks need their own stable interception surface.
- Full page: [`lab_21_handoff/THEORY.md`](lab_21_handoff/THEORY.md)

### Lab 22 - Human Approval: Role, Action, Evidence, Revision, and Time

_An approval is a composite claim, and every part of it is checkable._

- **Question.** What makes an approval valid rather than just a yes/no flag?
- **Answer.** The approver must be human, eligible, within time, bound to the exact action/revision, and reference required evidence.
- **Nornyx does.** ApprovalAssertion + ApprovalRequest and ZoneCrossingRequest implement the composed approval semantics.
- **Observe.** AI approval is rejected; a valid human approval permits the governed external crossing.
- **Do not overclaim.** Nornyx validates a supplied assertion; it does not authenticate the human or operate an approval UI.
- Full page: [`lab_22_human_approval/THEORY.md`](lab_22_human_approval/THEORY.md)

### Lab 23 - Revocation and Temporal Validity

_Authority is evaluated at a moment in time, and the moment is an input._

- **Question.** Can authority that was once valid remain valid forever?
- **Answer.** No. Identities, memberships, delegations, handoffs, approvals, and revocations are evaluated at decision_at.
- **Nornyx does.** The lab adds a schema-valid revocation targeting the canonical delegation, regenerates/locks, then reevaluates.
- **Observe.** The previously valid delegation becomes DELEGATION_INACTIVE.
- **Do not overclaim.** A real governance change should also follow the project's revision and re-approval discipline.
- Full page: [`lab_23_revocation_time/THEORY.md`](lab_23_revocation_time/THEORY.md)

## Part V - RUNTIME AUTHORIZATION AND EVIDENCE

### Lab 24 - Generate Agentic Controls and Verify the Network Lock

_A decision is only trustworthy if you know exactly which contract produced it._

- **Question.** How do runtime decisions know they are using the exact reviewed contract?
- **Answer.** Load only from a validated contract plus a verified content-addressed network lock.
- **Nornyx does.** agentic-network generate/lock/lock-check binds deterministic artifacts and contract content.
- **Observe.** The lock passes before an edit and fails after contract drift.
- **Do not overclaim.** The lock binds bytes and revision state; it does not attest live execution.
- Full page: [`lab_24_agentic_lock/THEORY.md`](lab_24_agentic_lock/THEORY.md)

### Lab 25 - Framework-Neutral Authorization SPI

_The SPI answers a question. It never performs an action._

- **Question.** How does application code ask Nornyx a runtime authorization question?
- **Answer.** Construct a typed request, evaluate it through a lock-verified Authorizer, then let a PEP decide whether to execute.
- **Nornyx does.** The public nornyx.agentic SPI exposes load_authorizer, typed requests, Decision, EvaluationContext, and EvidenceRecorder.
- **Observe.** Allowed, denied, and revision-mismatch decisions are demonstrated and a runtime-event stream validates locally.
- **Do not overclaim.** The Authorizer executes no tool and authenticates no caller.
- Full page: [`lab_25_authorization_spi/THEORY.md`](lab_25_authorization_spi/THEORY.md)

### Lab 26 - CrewAI: Govern a Synchronous Tool

_Wrapping the tool is what makes the framework governable._

- **Question.** Can the same CrewAI task be run with and without Nornyx and prove the denied business callable did not execute?
- **Answer.** Yes, on the supported synchronous wrapped tool surface.
- **Nornyx does.** The supported adapter wraps CrewAI BaseTool._run and gates the business callable through the core SPI before execution.
- **Observe.** Plain CrewAI executes the callable once; the governed PolicyAdvisor tool request is denied and ledger executions remain zero.
- **Do not overclaim.** Coverage is synchronous tool invocation only; async, agent/task interception, and direct bypass are outside declared coverage.
- Full page: [`lab_26_crewai/THEORY.md`](lab_26_crewai/THEORY.md)

### Lab 27 - LangGraph: Govern Synchronous StateGraph Nodes

_A governed node is an ordinary node that asks first._

- **Question.** Can Nornyx govern a real LangGraph node including occurrence identity?
- **Answer.** Yes, for supported synchronous StateGraph nodes explicitly wrapped with the adapter.
- **Nornyx does.** make_governed_node maps public Runtime.execution_info to Nornyx occurrence/attempt state.
- **Observe.** The plain node executes; the governed unauthorized node is denied before the callable runs.
- **Do not overclaim.** Async nodes, remote execution, graph topology, and implicit subgraph/ToolNode internals are not automatically covered.
- Full page: [`lab_27_langgraph/THEORY.md`](lab_27_langgraph/THEORY.md)

### Lab 28 - Validate Runtime-Event Evidence

_Validation proves the records fit the contract. It does not prove the records are true._

- **Question.** After an action runs, how do we prove the supplied event stream belongs to the exact governance state?
- **Answer.** Bind every event to network, contract digest, lock digest, and subject revision, then validate the supplied stream.
- **Nornyx does.** EvidenceRecorder emits standardized events and evidence-validate checks the exact contract/lock/revision.
- **Observe.** The programmatic report and CLI validation pass for a correctly ordered allowed capability/tool observation.
- **Do not overclaim.** Conformance of supplied records is not runtime truth or distributed causal proof.
- Full page: [`lab_28_runtime_evidence/THEORY.md`](lab_28_runtime_evidence/THEORY.md)

### Lab 29 - Occurrences, Retries, Loops, Parallel Branches, and Resume

_A loop is not a replay, and a resume is not a restart._

- **Question.** How do we avoid treating legitimate repeated work as replay?
- **Answer.** Give each logical operation/occurrence/attempt explicit identity and resume from a validated cumulative prefix.
- **Nornyx does.** Runtime-events 1.1 explicit mode and EvidenceRecorder.for_occurrences/resume model repeated execution.
- **Observe.** Two distinct occurrences validate and the resumed stream grows cumulatively.
- **Do not overclaim.** Differential chunks and multi-producer merging are not supported by this recorder model.
- Full page: [`lab_29_occurrences_resume/THEORY.md`](lab_29_occurrences_resume/THEORY.md)

### Lab 30 - Negative Controls, Bypass, and Runtime Conformance

_Coverage is a claim about surfaces, and the honest way to state it is to demonstrate the gap._

- **Question.** Does adapter coverage mean the whole application is governed?
- **Answer.** No. Cooperative Tier 2 covers declared wrapped surfaces only; bypass must remain visible as a negative control.
- **Nornyx does.** The conformance kit executes real supported adapter paths and records declared coverage versus observed behavior.
- **Observe.** A direct underlying function call executes outside the adapter; conformance is run separately.
- **Do not overclaim.** Tier 3 independent runtime assurance requires an external enforcement/attestation system.
- Full page: [`lab_30_conformance_bypass/THEORY.md`](lab_30_conformance_bypass/THEORY.md)

## Part VI - INTEROPERABILITY, HYPERSCALERS, AND CAPSTONE

### Lab 31 - OpenID AuthZEN Interoperability

_Speak a standard at the boundary; keep your meaning at home._

- **Question.** Can Nornyx exchange an authorization decision in a standard shape without becoming a hosted PDP?
- **Answer.** Yes. Its current public AuthZEN bridge maps Nornyx CapabilityRequest/Decision to OpenID AuthZEN Authorization API 1.0 shapes locally.
- **Nornyx does.** nornyx.agentic.authzen is a codec/local evaluation bridge: no HTTP server/client, caller auth, policy distribution, or PEP ownership.
- **Observe.** The Nornyx capability request becomes an AuthZEN request and evaluates to an AuthZEN boolean decision with Nornyx context preserved.
- **Do not overclaim.** The Nornyx mapping profile is project-defined; this is not a claim of a hosted AuthZEN service or Tier-3 enforcement.
- Full page: [`lab_31_authzen/THEORY.md`](lab_31_authzen/THEORY.md)

### Lab 32 - Hyperscaler-Neutral Governance Strategy

_Meaning in Nornyx, exchange at the boundary, enforcement in the PEP._

- **Question.** How should Nornyx integrate with cloud gateways, IAM, agents, MCPs, and other PEPs without becoming provider-specific?
- **Answer.** Keep governance meaning and evidence portable, use a standard exchange at the boundary, and let the chosen PEP/runtime enforce.
- **Nornyx does.** The code builds a tiny PEP around the AuthZEN exchange to demonstrate the architectural split.
- **Observe.** An allowed portable request executes once; a denied request leaves the side-effect count unchanged.
- **Do not overclaim.** The sample PEP is training code. Nornyx Core does not own hyperscaler gateway deployment, IAM, sandboxing, or telemetry.
- Full page: [`lab_32_hyperscaler_neutral/THEORY.md`](lab_32_hyperscaler_neutral/THEORY.md)

### Lab 33 - Capstone: Build the Governed Acme AI Service Platform

_Every layer proves one thing, and an honest system never borrows proof from a neighbour._

- **Question.** What does an end-to-end governed agentic application look like when all layers are kept honest?
- **Answer.** It separates design-time contract/lock, typed authorization, bounded delegation, sharing controls, human approval, business execution, and evidence validation.
- **Nornyx does.** The capstone uses the canonical support network and the public SPI, records real business-side-effect markers, and validates the resulting evidence against the lock.
- **Observe.** Classification is allowed, refund proposal is delegated, token sharing is denied, external sharing pauses for human approval, and evidence validates.
- **Do not overclaim.** The capstone remains cooperative Tier 2 and local/offline; production identity, independent enforcement, deployment, and runtime attestation are outside Nornyx Core.
- Full page: [`lab_33_capstone/THEORY.md`](lab_33_capstone/THEORY.md)

## Where to read the source

Paths are relative to the pinned checkout (`.nornyx-source/`).

| Capability | Path |
|---|---|
| Core overview / quick start | `README.md` |
| Repository adoption / drift / workspace | `docs/USE_IN_YOUR_REPO.md` |
| Governed packages | `docs/governed-package-profile.md` |
| Agentic network canonical contract | `examples/agentic_network_support/support_network.nyx` |
| Authorization SPI | `nornyx/agentic/authz.py; docs/agentic-network/12_AUTHORIZATION_SPI.md` |
| Runtime evidence | `docs/agentic-network/06_RUNTIME_EVIDENCE.md` |
| CrewAI adapter | `adapters/nornyx-agentic-adapters/src/nornyx_agentic_adapters/crewai_adapter.py` |
| LangGraph adapter | `adapters/nornyx-agentic-adapters/src/nornyx_agentic_adapters/langgraph.py` |
| Runtime conformance | `adapters/nornyx-agentic-adapters/README.md` |
| AuthZEN interoperability | `nornyx/agentic/authzen.py; docs/69_AUTHZEN_INTEROPERABILITY.md` |
| Language/schema detail | `book/manuscript/app_a_language_reference.md` |
| Public CLI/API detail | `book/manuscript/app_b_cli_api_reference.md` |

## Course completion standard

You are at Hero level when you can answer each item with code, an observable artifact/decision, and an explicit assurance boundary - not just definitions.

---

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._
