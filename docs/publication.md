# Publication and versioning

## Public identifiers

The entry ontology IRI is `https://w3id.org/honeystuff/`. Module ontology IRIs append `infrastructure`, `interaction`, `evidence`, or `enrichment` without a trailing slash. Term IRIs append `/LocalName` to a module IRI. Version IRIs append `/0.1.0` to the entry base or module IRI.

Only application vocabulary IRIs were migrated from the provisional base. Instance IRIs, UCO 1.5.0 IRIs, and PROV-O IRIs retain their identities.

## Resolution

The w3id.org service stores redirects, not ontology documents. Its configuration is maintained in `ids/honeystuff/.htaccess` in the separate w3id.org repository.

Unversioned ontology and term IRIs redirect with HTTP 303 to GitHub Raw Turtle when `Accept` contains `text/turtle`, and otherwise to the current HTML documentation at <https://ogabiruuu.github.io/honeystuff/>. Term HTML redirects address the corresponding generated page. The simple Accept dispatch does not rank media types by quality weights; clients should explicitly request `text/turtle`.

Current RDF follows the repository's `main` branch. Version 0.1.0 redirects always return the commit-pinned RDF document, including for browsers: historical HTML is not published. No generic version pattern is used; each released version must be registered explicitly.

GitHub Raw currently serves Turtle with `Content-Type: text/plain`. Consumers must support this response, or explicitly select a Turtle parser. This is an interoperability limitation, not something a header on the w3id redirect can correct.

## Release procedure

1. Review the five ontology documents, their `owl:versionInfo`, version IRIs, and versioned imports. Initially, all modules are released together.
2. Validate Turtle, the local catalog, and competency queries. Regenerate HTML with `.venv/bin/python scripts/gen_docs.py`.
3. Commit the approved publication and create the Git tag `v0.1.0` on that commit. Use the full commit hash, rather than a movable tag name, in version-specific raw URLs.
4. Push the commit and tag to `OGabiruuu/honeystuff`. The existing Pages workflow publishes `www`; it does not publish Turtle.
5. Verify every raw destination at the pinned commit and the current HTML pages. Check the consumers' ability to load GitHub Raw Turtle before submitting the w3id pull request.
6. Submit the separate w3id redirect change only after its destinations are publicly accessible. Run its checker and exercise its rules with Apache.
7. For subsequent releases, add new version-specific redirects without changing existing version destinations. Keep the unversioned routes pointing to the current branch and documentation.

A local commit/tag or prepared redirect does not mean publication has occurred. The ontology push, successful Pages deployment, and deployment of the w3id change are separate steps. A GitHub Release with release notes is optional.

## Version numbers

The ontology currently declares `0.1.0`; this publication retains that number. A detailed compatibility policy for future version increments remains to be agreed before the next release. OWL does not prescribe semantic versioning. Never overwrite the contents associated with an already published version IRI.
