# Local verification (pre-release)

Original Windows run: Python 3.12.10; `run.bat`; 0.70 s (student's console capture). 25 raw response SHA-256 checks passed.

Independent offline verification: Linux, Python 3.13.5, NumPy 2.3.5, pandas 2.2.3, Matplotlib 3.10.8 (existing environment, not a newly installed Windows environment). A temporary Git snapshot was cloned into an empty directory and `bash run.sh` completed in 0.58 s. All 25 response hashes passed; all 11 numeric outputs matched the original Windows values to floating-point precision (relative and absolute tolerance 1e-12). This temporary local test is not a published GitHub release or Task 4 partner reproduction. The student must run the clean Windows install/clone and publish the tag before release.
