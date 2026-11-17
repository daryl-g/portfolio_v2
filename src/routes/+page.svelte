<script lang="ts">
	// Custom components
	import Hero from '#lib/components/home/Hero.svelte';
	import Blog from '#lib/components/home/Blog.svelte';
	import ShowcaseGrid from '#lib/components/home/ShowcaseGrid.svelte';
</script>

<div class="home-container">
	<div class="hero-section">
		<Hero />
	</div>
	<div class="projects-showcase">
		<ShowcaseGrid />
	</div>
	<div class="blog">
		<Blog />
	</div>
</div>

<style>
	.home-container {
		display: flex;
		flex-direction: column;
		gap: 1rem;
		width: 95%;
		margin-inline: auto;
		margin-top: 3.5rem;
	}

	.hero-section,
	.blog,
	.projects-showcase {
		background-color: #0e101580;
		border-radius: 20px;
		overflow-y: hidden;
	}

	/* Responsive */
	@media (min-width: 768px) {
		.home-container {
			display: grid;
			grid-template:
				'hero blog' auto
				'projects blog' auto
				/ 1.5fr 1fr;
			gap: 2rem 3rem;
			height: 90dvh;
		}
		.hero-section {
			grid-area: hero;
		}
		.projects-showcase {
			grid-area: projects;
		}
		.blog {
			grid-area: blog;
		}
	}
</style>
