# Project Constitution

## Purpose and scope

This constitution defines the engineering principles and delivery workflow for
the entire project. It applies to application code, data models, APIs, tests,
and supporting documentation. Feature-specific requirements belong in their
specifications and must not be inferred from this document.

## Core principles

### 1. Spec-driven delivery

Every non-trivial behavior change MUST follow this sequence:

1. **Specification** — define the problem, users or systems affected,
   observable behavior, acceptance criteria, and explicit non-goals.
2. **Plan** — describe the implementation approach, affected components, and
   important technical decisions or trade-offs.
3. **Tasks** — break the approved plan into bounded, verifiable work items and
   record their dependencies.
4. **Implementation** — make changes that satisfy the specification and plan;
   do not expand scope without updating them.
5. **Verification** — run focused tests and applicable checks, confirm the
   acceptance criteria, and report any remaining limitations.

Small maintenance changes may use a proportionate specification, but their
intended outcome and verification MUST still be clear before implementation.
When implementation reveals a conflict or missing requirement, update the
relevant specification or plan before proceeding.

### 2. Readable, typed Python

Python code MUST favor clear names, straightforward control flow, and type
annotations on public interfaces and non-trivial data flows. Follow existing
project conventions and use the least complex design that fully meets the
approved requirements. Avoid unnecessary abstractions and untyped escape
hatches.

### 3. Behavior-focused verification

Changes that introduce or modify behavior MUST have focused automated tests
for the important expected outcomes and relevant edge cases. Tests MUST
validate externally observable behavior rather than merely restating
implementation details. Use existing test and lint tooling; do not introduce
new tooling without a project need.

### 4. Explicit validation and failures

Inputs MUST be validated at appropriate boundaries, and invalid or failed
operations MUST produce clear, actionable errors consistent with the API or
application conventions. Code MUST NOT silently ignore failures, convert
errors into success-shaped responses, or use broad exception handling without
a specific recovery policy.

### 5. Scoped, compatible changes

Implementation MUST stay within the approved specification. Preserve existing
behavior unless a change is explicitly required, and keep directly dependent
call sites consistent. Avoid unrelated cleanup. Update documentation that is
directly affected by a behavior or interface change.

### 6. Relational persistence with SQLAlchemy

Persistent relational data models MUST use SQLAlchemy and make identifiers,
constraints, nullability, and relationships explicit. Database changes MUST
preserve data integrity and be verified using the project's available
database and test setup. Do not encode relational associations as unvalidated
opaque values when a relational representation is required by the
specification.

## Compliance

Plans and implementation reviews MUST check changes against these principles.
Any exception MUST be justified in the feature plan, including its scope and
impact. If this constitution conflicts with a feature specification, pause and
resolve the conflict by amending the specification or this constitution
explicitly; do not silently bypass either document.
