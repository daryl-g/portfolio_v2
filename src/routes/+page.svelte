<script lang="ts">
	// Custom components
	import Hero from '#lib/components/home/Hero.svelte';
	import Blog from '#lib/components/home/Blog.svelte';
	import ShowcaseGrid from '#lib/components/home/ShowcaseGrid.svelte';
</script>

<div class="the-living-room-i-guess">
	<section class="when-you-open-the-door">
		<Hero />
	</section>
	<section class="heres-where-i-hang-my-medals">
		<ShowcaseGrid />
	</section>
	<section class="i-write-things-on-the-wall">
		<Blog />
	</section>
</div>

<style>
	.the-living-room-i-guess {
		display: flex;
		flex-direction: column;
		gap: 1rem;
		width: 95%;
		margin-inline: auto;
		margin-top: 1.5rem;
	}

	.when-you-open-the-door,
	.i-write-things-on-the-wall,
	.heres-where-i-hang-my-medals {
		background-color: #0e101580;
		border-radius: 20px;
		overflow-y: hidden;
	}

	.heres-where-i-hang-my-medals {
		height: 90dvh;
	}

	/* Responsive */
	@media (min-width: 1024px) {
		.the-living-room-i-guess {
			display: grid;
			grid-template:
				'hero blog' auto
				'projects blog' auto
				/ 1.5fr 1fr;
			gap: 2rem 3rem;
			height: 90dvh;
		}
		.when-you-open-the-door {
			grid-area: hero;
		}
		.heres-where-i-hang-my-medals {
			grid-area: projects;
			height: 100%;
		}
		.i-write-things-on-the-wall {
			grid-area: blog;
		}
	}
</style>
