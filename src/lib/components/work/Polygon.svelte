<script lang="ts">
	// Ring values
	const rings: {
		value: number; // Stars instead of arbitrary percentiles
		color: string; // Follows Football Manager's colour scheme
	}[] = [
		{ value: 1, color: '#b70005' },
		{ value: 2, color: '#c97300' },
		{ value: 3, color: '#d0a000' },
		{ value: 4, color: '#7dae00' },
		{ value: 5, color: '#00a83f' }
	];

	// Some constant values
	const metricsNo: number = 5;
	const center: number = 150;
	const radius: number = 100;

	// Function to draw polygon points
	function point(distance: number, index: number) {
		const angle = -Math.PI / 2 + (2 * Math.PI * index) / metricsNo;

		return {
			x: center + distance * Math.cos(angle),
			y: center + distance * Math.sin(angle)
		};
	}

	function polygonPoints(values: number[]) {
		return values
			.map((value, index) => {
				const { x, y } = point((radius * value) / 100, index);
				return `${x},${y}`;
			})
			.join(' ');
	}
</script>

<div class="polygon-container">
	<svg
		viewBox="0 0 300 300"
		role="img"
		aria-labelledby="attributes-radar"
		xmlns="http://www.w3.org/2000/svg"
	>
		<title id="radar-title">Attributes Radar</title>

		{#each [...rings].reverse() as ring}
			<polygon points={polygonPoints(Array(metricsNo).fill(ring.value * 20))} fill={ring.color} />
		{/each}
	</svg>
</div>

<style></style>
