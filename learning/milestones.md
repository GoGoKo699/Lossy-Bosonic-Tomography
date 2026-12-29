# Thirty steps from a photon budget to the detector limit

The [bridge](bridge.md) gives the review sections and a worked example. Each question names its prerequisites and a task that connects the answer to the next part of the argument.

## Background

**M01. What is the energy budget?** Start with number probabilities. Relate their first moment to the cost of a rare high-energy component. See the [model and identities](../science/README.md).

**M02. How does a complex amplitude move a packet?** M01. Convert a real displacement to position and energy in the review's units and then ours. See the [optical bridge](bridge.md).

**M03. Which norm measures failure?** M01. Turn equal-prior testing success into half trace norm and distinguish amplitude from population. See the [model and identities](../science/README.md).

**M04. What does a loss port add?** M02. Mix the field with vacuum. Trace the square root of transmission through the two displacements. See the [model and identities](../science/README.md).

**M05. What can one homodyne shot measure?** M02. Choose a quadrature for a specified Fourier direction. Its phase score has bounded modulus. See the [optical bridge](bridge.md).

**M06. What does simultaneous readout change?** M05. Compute the vacuum score for both detectors to expose the extra Gaussian. See the [optical bridge](bridge.md).

**M07. Do coherent tests characterize all inputs?** M06. Extract the number basis coefficients of a bounded operator from its coherent diagonal. See the [model and identities](../science/README.md).

**M08. How does a kernel become a Fourier function?** M02. Write the displacement in position coordinates. Identify translation and modulation separately. See the [model and identities](../science/README.md).

**M09. What identity recovers an entry?** M08. Track the Jacobian and apply Plancherel with a single matrix unit, keeping index order. See the [model and identities](../science/README.md).

**M10. What survives independent repetition?** M03, M05. Compare square-root gains for a bounded sample mean with a tensor-product test. See the [optical bridge](bridge.md).

**M11. How do photons set a Fourier scale?** M01, M02, M09. Relate the cost of a translated wave packet to the radius needed to see its phase. See the [optical bridge](bridge.md).

**M12. Which resource does the comparison charge?** M04–M11. Specify all three receiver classes and identify the same input risk underlying their different observations. See the [model and identities](../science/README.md).

## Narrative and innovation

**M13. How much state can be dropped?** M03, M12. Project a purification. Keep the leading constant when converting the tail probability to distance. See the [reconstruction](../science/reconstruction.md).

**M14. Why keep only a border of the matrix?** M13. Use positivity to discard a square block and explain why dropping the adjacent cross block could fail. See the [reconstruction](../science/reconstruction.md).

**M15. How is a physical answer enforced?** M14. Exhibit a feasible subnormalized fit and bound the distance added by normalization. See the [reconstruction](../science/reconstruction.md).

**M16. Where is the last significant Fourier point?** M09, M14. Expand a displacement by residual photon number and control the absolute sum without relying on cancellation. See the [reconstruction](../science/reconstruction.md).

**M17. Why does the inner cutoff grow slowly?** M16. Compare the logarithm of the small-index contribution with the large-index Stirling penalty. See the [reconstruction](../science/reconstruction.md).

**M18. Can a rare tail spoil the reconstruction?** M17. Integrate the envelope with its logarithmic slope. Use only boundedness of the input characteristic. See the [reconstruction](../science/reconstruction.md).

**M19. Can one record serve all entries?** M05, M18. Weight a disk sample for each kernel and use a union bound despite correlations across entries. See the [reconstruction](../science/reconstruction.md).

**M20. What sets the cost of inversion?** M06, M19. Square the compensation to obtain the logarithmic copy price and take limits in order. See the [reconstruction](../science/reconstruction.md).

**M21. What could defeat a lower bound?** M11, M20. Contrast a Gaussian leak with an exact empty strip in the characteristic function. See the [testing bound](../science/converse.md).

**M22. How can compact support cost almost nothing?** M02, M21. Approximate the ground state in the oscillator energy form before translating it. See the [testing bound](../science/converse.md).

**M23. How far apart are the two signs?** M13, M22. Compute their overlap and check that both error balls remain disjoint after dilution. See the [testing bound](../science/converse.md).

**M24. What remains small after differentiation?** M08, M23. Move polynomial weights through the partial transform and charge only polynomial growth to translations. See the [testing bound](../science/converse.md).

**M25. Why add the same light twice?** M23. Explain why a small background protects the denominator of a quadratic test while preserving separation. See the [testing bound](../science/converse.md).

**M26. Does the mask survive loss?** M04, M25. Normalize each thinning column, then use Jensen once for the channel and once for the detector. See the [testing bound](../science/converse.md).

**M27. How does a quantum denominator differ?** M24, M26. Factor through a dense range to handle a noncommuting inverse without assuming it is bounded. See the [testing bound](../science/converse.md).

**M28. What rules out a joint advantage?** M10, M27. Multiply one plus the divergence before applying the trace bound, retaining the squared exponent. See the [testing bound](../science/converse.md).

**M29. Which constant belongs to heterodyne?** M06, M24, M28. Apply the same reasoning to the entire classical law and track the added vacuum term. See the [testing bound](../science/converse.md).

**M30. What has been identified sharply?** M12, M20, M28, M29. Match the two limits. Explain why preprocessing, vanishing loss or a hard cutoff would require a fresh comparison. See the [model and identities](../science/README.md).
