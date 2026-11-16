<script lang="ts">
	// Custom component
	import Divider from '$lib/components/Divider.svelte';
	import Timeline from '$lib/components/work/Timeline.svelte';
	import Polygon from '$lib/components/work/Polygon.svelte';
</script>

<div class="experience-content">
	<div class="experience-timeline">
		<Timeline />
		<div class="experience-controls">
			<div class="cv-redirect">
				<a
					class="cv-button"
					href="https://dgouilard5.wordpress.com/wp-content/uploads/2026/10/hoang-thai-dao-resume.pdf"
					target="_blank"
					rel="noopener noreferrer"
					referrerpolicy="no-referrer-when-downgrade"
				>
					<button type="button">
						<p>Resume</p>
						<span class="material-symbols-outlined">arrow_outward</span>
					</button>
				</a>
			</div>
		</div>
	</div>
	<div class="polygon-and-stars">
		<Polygon />
		<Divider thickness={'1px'} />
		<div class="experience-stars">
			<span>.</span>
		</div>
	</div>
</div>

<style>
	.experience-content {
		display: grid;
		gap: 1rem;
		width: 95vw;
		margin-top: 2.5rem;
		margin-inline: auto;
		border-radius: 20px;
	}

	.experience-timeline,
	.polygon-and-stars {
		display: flex;
		flex-direction: column;
		height: 90vh;
		background-color: #0a002bcc;
		border-radius: inherit;
		overflow-y: auto;
		scrollbar-width: none;
		-ms-overflow-style: none;
	}

	.experience-timeline::-webkit-scrollbar {
		width: 0px;
		background: transparent;
	}

	/* Graph styling */
	.experience-timeline {
		gap: 1rem;
	}

	/* Button styling */
	.experience-controls {
		display: flex;
		flex-direction: row;
		width: 95%;
		justify-content: flex-end;
		margin-bottom: 1rem;
		margin-inline: auto;
	}

	.cv-redirect button {
		display: flex;
		padding: 0.4rem 0.6rem;
		background-color: #bb9af7;
		border-radius: 10px;
		font-size: 1.1rem;
		font-weight: 500;
		cursor: pointer;
		transition:
			background-color 180ms ease,
			color 180ms ease;
	}

	.cv-redirect button:hover {
		background-color: transparent;
		color: #bb96f7;
	}

	.cv-redirect span {
		font-size: 1.6rem;
		margin-left: 0.2rem;
	}

	/* Responsive layout */
	@media (min-width: 768px) {
		.experience-content {
			grid-template-columns: 1.5fr 1fr;
			grid-template-rows: auto;
		}
	}
	@media (max-width: 767px) {
		.experience-content {
			grid-template-columns: auto;
			grid-template-rows: auto auto;
		}
		.experience-controls {
			justify-content: flex-start;
		}
	}
</style>
