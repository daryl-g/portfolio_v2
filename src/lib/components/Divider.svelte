<script lang="ts">
	// Adjustable variables
	let {
		startColor = '#0a002200',
		middleColor = '#00ffd2',
		endColor = '#0a002200',
		thickness = '2px'
	}: {
		startColor?: string;
		middleColor?: string;
		endColor?: string;
		thickness?: string;
	} = $props();
</script>

<hr
	class="make-it-more-eye-pleasing"
	style:--gradient-start={startColor}
	style:--gradient-middle={middleColor}
	style:--gradient-end={endColor}
	style:--divider-thickness={thickness}
/>

<style>
	.make-it-more-eye-pleasing {
		width: 100dvw;
		height: var(--divider-thickness);
		flex: 0 0 var(--divider-thickness);
		margin: 0;
		background: linear-gradient(
			90deg,
			var(--gradient-start) 4%,
			var(--gradient-middle) 50%,
			var(--gradient-end) 96%
		);
		border: 0;
	}
</style>
