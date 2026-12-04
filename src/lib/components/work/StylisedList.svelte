<script lang="ts">
	// List of previous experience
	import experiences from '#lib/data/experiences_list.json';

	// Custom component
	import Divider from '../Divider.svelte';
</script>

<div class="too-beeg-to-fit-the-screen">
	{#each experiences.experiences as work}
		<div class="i-did-something-or-at-least-i-hoped-i-did">
			<div class="who-paid-me-and-what-i-did-for-them">
				<h3 class="what-i-did">{work.title}</h3>
				<a
					href={work.link}
					target="_blank"
					rel="noopener"
					referrerpolicy="no-referrer-when-downgrade"
				>
					<h2 class="who-paid-me" style="color: {work.colour}">{work.company}</h2>
				</a>
			</div>
			<Divider
				startColor={'#0a002bff'}
				middleColor={work.colour}
				endColor={'#0a002bff'}
				thickness={'1px'}
			/>
			<div class="if-the-year-isnt-already-big-enough">
				<h2 class="when-was-this">{work.yearFrom} - {work.yearTo}</h2>
			</div>
		</div>
	{/each}
</div>

<style>
	.too-beeg-to-fit-the-screen {
		width: 100%;
		height: 100%;
		display: flex;
		flex-direction: column;
		overflow-y: scroll;
	}

	.i-did-something-or-at-least-i-hoped-i-did {
		margin: 1rem 2rem 0 2rem;
	}

	.who-paid-me-and-what-i-did-for-them {
		display: flex;
		flex-direction: row;
		gap: 0.8rem;
		justify-content: flex-end;
		margin-bottom: 0.2rem;
	}

	.who-paid-me {
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: 1.6rem;
	}

	.what-i-did {
		color: #fff;
		font-family: 'Inter', system-ui, sans-serif;
		font-weight: 400;
		font-size: 1rem;
		margin-top: auto;
		margin-bottom: 0.2rem;
	}

	.if-the-year-isnt-already-big-enough {
		display: flex;
		flex-direction: row;
		margin-top: 0.2rem;
	}

	.when-was-this {
		color: #240393e6;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: 1.5rem;
	}
</style>
